from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import timedelta

from .models import Plan, Server, Subscription, Payment
from .utils import generate_fake_config


def _active_subscription(user):
    return (
        Subscription.objects.filter(user=user, is_active=True, end_date__gte=timezone.now())
        .order_by('-end_date')
        .first()
    )


@login_required
def dashboard_view(request):
    subscription = _active_subscription(request.user)
    history = Subscription.objects.filter(user=request.user).order_by('-created_at')[:5]
    context = {
        'subscription': subscription,
        'history': history,
        'has_active': subscription is not None,
    }
    return render(request, 'dashboard/index.html', context)


@login_required
def plans_view(request):
    plans = Plan.objects.filter(is_active=True).order_by('order')
    subscription = _active_subscription(request.user)
    return render(request, 'dashboard/plans.html', {'plans': plans, 'subscription': subscription})


@login_required
def checkout_stub_view(request, plan_id):
    """
    Заглушка оплаты: сразу помечает платёж успешным и продлевает подписку.
    Когда подключите реальную платёжную систему (ЮKassa/Stripe/др.):
      1. Здесь нужно создавать Payment(status=PENDING) и редиректить
         пользователя на страницу оплаты провайдера.
      2. В вебхуке провайдера переводить Payment в SUCCESS и вызывать
         ту же логику продления подписки, что и ниже.
    """
    plan = get_object_or_404(Plan, id=plan_id, is_active=True)

    payment = Payment.objects.create(
        user=request.user,
        plan=plan,
        amount=plan.price,
        status=Payment.Status.SUCCESS,
        provider=Payment.Provider.STUB,
        paid_at=timezone.now(),
    )

    current = _active_subscription(request.user)
    start = current.end_date if current else timezone.now()
    end_date = start + timedelta(days=plan.duration_days)

    server = current.server if current else Server.objects.filter(is_active=True).first()

    subscription = Subscription.objects.create(
        user=request.user,
        plan=plan,
        server=server,
        start_date=timezone.now(),
        end_date=end_date,
        is_active=True,
        config_text=generate_fake_config(server, request.user.username),
    )

    messages.success(request, f'Тариф «{plan.name}» подключён. Оплата прошла (тестовый режим).')
    return redirect('dashboard:payment_success', payment_id=payment.id)


@login_required
def payment_success_view(request, payment_id):
    payment = get_object_or_404(Payment, id=payment_id, user=request.user)
    return render(request, 'dashboard/payment_success.html', {'payment': payment})


@login_required
def servers_view(request):
    servers = Server.objects.filter(is_active=True).order_by('country')
    subscription = _active_subscription(request.user)
    return render(request, 'dashboard/servers.html', {'servers': servers, 'subscription': subscription})


@login_required
def select_server_view(request, server_id):
    subscription = _active_subscription(request.user)
    if not subscription:
        messages.error(request, 'Сначала подключите тариф.')
        return redirect('dashboard:plans')
    server = get_object_or_404(Server, id=server_id, is_active=True)
    subscription.server = server
    subscription.config_text = generate_fake_config(server, request.user.username)
    subscription.save()
    messages.success(request, f'Сервер изменён на {server.country}.')
    return redirect('dashboard:servers')


@login_required
def download_config_view(request):
    subscription = _active_subscription(request.user)
    if not subscription:
        messages.error(request, 'У вас нет активной подписки.')
        return redirect('dashboard:plans')
    if not subscription.config_text:
        subscription.config_text = generate_fake_config(subscription.server, request.user.username)
        subscription.save()
    response = HttpResponse(subscription.config_text, content_type='text/plain')
    response['Content-Disposition'] = 'attachment; filename="zenboost-vpn.conf"'
    return response
