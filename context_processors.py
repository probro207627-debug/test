from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class ZenUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'phone', 'is_active', 'is_staff', 'created_at')
    list_filter = ('is_active', 'is_staff', 'created_at')
    search_fields = ('username', 'email', 'phone')
    ordering = ('-created_at',)
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительно', {'fields': ('phone', 'created_at')}),
    )
    readonly_fields = ('created_at',)
