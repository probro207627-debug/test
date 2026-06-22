from django.core.management.base import BaseCommand
from apps.vpn.models import Plan, Server


class Command(BaseCommand):
    help = 'Заполняет базу демонстрационными тарифами и серверами ZenBoost VPN'

    def handle(self, *args, **options):
        plans = [
            dict(name='Старт', slug='start', price=199, duration_days=30, devices=1,
                 traffic_gb=50, description='Чтобы попробовать без риска', order=1),
            dict(name='Оптимальный', slug='optimal', price=499, duration_days=90, devices=3,
                 traffic_gb=0, description='Лучший баланс цены и возможностей',
                 is_popular=True, order=2),
            dict(name='Безлимит Год', slug='unlimited-year', price=1490, duration_days=365,
                 devices=5, traffic_gb=0, description='Максимум на весь год', order=3),
        ]
        for data in plans:
            plan, created = Plan.objects.update_or_create(slug=data['slug'], defaults=data)
            self.stdout.write(self.style.SUCCESS(f'{"Создан" if created else "Обновлён"} тариф: {plan.name}'))

        servers = [
            dict(name='nl-1', country='Нидерланды', city='Амстердам', flag='🇳🇱', ip_address='185.10.10.11', load_percent=22),
            dict(name='de-1', country='Германия', city='Франкфурт', flag='🇩🇪', ip_address='185.10.10.12', load_percent=35),
            dict(name='fi-1', country='Финляндия', city='Хельсинки', flag='🇫🇮', ip_address='185.10.10.13', load_percent=18),
            dict(name='us-1', country='США', city='Нью-Йорк', flag='🇺🇸', ip_address='185.10.10.14', load_percent=58, is_premium=True),
            dict(name='sg-1', country='Сингапур', city='Сингапур', flag='🇸🇬', ip_address='185.10.10.15', load_percent=44, is_premium=True),
            dict(name='tr-1', country='Турция', city='Стамбул', flag='🇹🇷', ip_address='185.10.10.16', load_percent=29),
        ]
        for data in servers:
            server, created = Server.objects.update_or_create(ip_address=data['ip_address'], defaults=data)
            self.stdout.write(self.style.SUCCESS(f'{"Создан" if created else "Обновлён"} сервер: {server.country}'))

        self.stdout.write(self.style.SUCCESS('Готово! Демо-данные загружены.'))
