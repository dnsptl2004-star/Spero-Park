"""Admin configuration for core models."""
from django.contrib import admin
from .models import AuditLog, SiteSetting


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('park_name', 'timings', 'phone', 'email', 'updated_at')


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'user', 'action', 'model_name', 'object_repr')
    list_filter = ('action', 'model_name', 'created_at')
    search_fields = ('object_repr', 'model_name', 'user__username')
    readonly_fields = ('user', 'action', 'model_name', 'object_id', 'object_repr', 'created_at')
