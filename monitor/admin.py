from django.contrib import admin
from .models import SystemHealth

@admin.register(SystemHealth)
class SystemHealthAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'cpu_usage_percent',
        'memory_usage_percent',
        'disk_usage_percent',
        'status',
        'created_at'
    )
    list_filter = ('status', 'created_at')
    ordering = ('-created_at',)

