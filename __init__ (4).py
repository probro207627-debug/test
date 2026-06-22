from django.conf import settings
from django.db import models
from django.utils import timezone


class Plan(models.Model):
    """Тарифный план подписки."""
    name = models.CharField('Название', max_length=50)
    slug = models.SlugField('Слаг', max_length=50, unique=True)
    price = models.DecimalField('Цена, ₽', max_digits=8, decimal_places=2)
    duration_days = models.PositiveIntegerField('Срок действия, дней')
    devices = models.PositiveSmallIntegerField('Кол-во устройств', default=1)
    traffic_gb = models.PositiveIntegerField('Трафик, ГБ (0 = безлимит)', default=0)
    description = models.CharField('Короткое описание', max_length=200, blank=True)
    is_popular = models.BooleanField('Популярный', default=False)
    is_active = models.BooleanField('Активен', default=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Тариф'
        verbose_name_plural = 'Тарифы'
        ordering = ['order', 'price']

    def __str__(self):
        return f'{self.name} — {self.price}₽/{self.duration_days}д.'

    @property
    def traffic_label(self):
        return 'Безлимит' if self.traffic_gb == 0 else f'{self.traffic_gb} ГБ'

    @property
    def price_per_month(self):
        if self.duration_days <= 0:
            return self.price
        return round(self.price / self.duration_days * 30, 0)


class Server(models.Model):
    """VPN-сервер (точка подключения)."""
    name = models.CharField('Название', max_length=50)
    country = models.CharField('Страна', max_length=50)
    city = models.CharField('Город', max_length=50, blank=True)
    flag = models.CharField('Флаг (эмодзи)', max_length=8, default='🌐')
    ip_address = models.GenericIPAddressField('IP-адрес')
    load_percent = models.PositiveSmallIntegerField('Загрузка, %', default=20)
    is_premium = models.BooleanField('Премиум-сервер', default=False)
    is_active = models.BooleanField('Активен', default=True)

    class Meta:
        verbose_name = 'Сервер'
        verbose_name_plural = 'Серверы'
        ordering = ['country', 'city']

    def __str__(self):
        return f'{self.flag} {self.country}, {self.city or self.name}'

    @property
    def load_level(self):
        if self.load_percent < 40:
            return 'low'
        if self.load_percent < 75:
            return 'mid'
        return 'high'


class Subscription(models.Model):
    """Активная или истёкшая подписка пользователя."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='subscriptions', verbose_name='Пользователь')
    plan = models.ForeignKey(Plan, on_delete=models.SET_NULL, null=True, verbose_name='Тариф')
    server = models.ForeignKey(Server, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Выбранный сервер')
    start_date = models.DateTimeField('Дата начала', default=timezone.now)
    end_date = models.DateTimeField('Действует до')
    is_active = models.BooleanField('Активна', default=True)
    config_text = models.TextField('Конфигурация подключения', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Подписка'
        verbose_name_plural = 'Подписки'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user} — {self.plan} до {self.end_date:%d.%m.%Y}'

    @property
    def is_valid(self):
        return self.is_active and self.end_date >= timezone.now()

    @property
    def days_left(self):
        delta = self.end_date - timezone.now()
        return max(delta.days, 0)


class Payment(models.Model):
    """Платёж за тариф. Сейчас — заглушка, готова для подключения реального провайдера."""

    class Status(models.TextChoices):
        PENDING = 'pending', 'Ожидает оплаты'
        SUCCESS = 'success', 'Оплачен'
        FAILED = 'failed', 'Ошибка оплаты'

    class Provider(models.TextChoices):
        STUB = 'stub', 'Тестовая заглушка'
        YOOKASSA = 'yookassa', 'ЮKassa'
        STRIPE = 'stripe', 'Stripe'
        CRYPTO = 'crypto', 'Криптовалюта'

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payments', verbose_name='Пользователь')
    plan = models.ForeignKey(Plan, on_delete=models.SET_NULL, null=True, verbose_name='Тариф')
    amount = models.DecimalField('Сумма, ₽', max_digits=8, decimal_places=2)
    status = models.CharField('Статус', max_length=10, choices=Status.choices, default=Status.PENDING)
    provider = models.CharField('Платёжная система', max_length=20, choices=Provider.choices, default=Provider.STUB)
    external_id = models.CharField('ID во внешней системе', max_length=100, blank=True)
    created_at = models.DateTimeField('Создан', auto_now_add=True)
    paid_at = models.DateTimeField('Оплачен', null=True, blank=True)

    class Meta:
        verbose_name = 'Платёж'
        verbose_name_plural = 'Платежи'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user} — {self.amount}₽ ({self.get_status_display()})'
