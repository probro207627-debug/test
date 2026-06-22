from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_view, name='index'),
    path('plans/', views.plans_view, name='plans'),
    path('plans/<int:plan_id>/checkout/', views.checkout_stub_view, name='checkout'),
    path('payment/<int:payment_id>/success/', views.payment_success_view, name='payment_success'),
    path('servers/', views.servers_view, name='servers'),
    path('servers/<int:server_id>/select/', views.select_server_view, name='select_server'),
    path('config/download/', views.download_config_view, name='download_config'),
]
