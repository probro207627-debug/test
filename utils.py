from django.contrib import admin
from .models import Plan, Server, Subscription, Payment


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration_days', 'traffic_label', 'devices', 'is_popular', 'is_active', 'order')
    list_editable = ('is_popular', 'is_active', 'order')
    list_filter = ('is_active', 'is_popular')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Server)
class ServerAdmin(admin.ModelAdmin):
    list_display = ('flag', 'country', 'city', 'ip_address', 'load_percent', 'is_premium', 'is_active')
    list_editable = ('load_percent', 'is_premium', 'is_active')
    list_filter = ('is_active', 'is_premium', 'country')
    search_fields = ('country', 'city', 'ip_address')


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('user', 'plan', 'server', 'start_date', 'end_date', 'is_active', 'days_left')
    list_filter = ('is_active', 'plan')
    search_fields = ('user__username', 'user__email')
    autocomplete_fields = ('user',)
    readonly_fields = ('created_at',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'plan', 'amount', 'status', 'provider', 'created_at', 'paid_at')
    list_filter = ('status', 'provider')
    search_fields = ('user__username', 'user__email', 'external_id')
    readonly_fields = ('created_at',)
