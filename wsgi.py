def site_context(request):
    """Глобальные данные, доступные во всех шаблонах (бренд, навигация)."""
    return {
        'SITE_NAME': 'ZenBoost VPN',
        'SUPPORT_EMAIL': 'support@zenboost.vpn',
    }
