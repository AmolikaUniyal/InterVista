from django.contrib import admin

from .models import AIUsageLog


@admin.register(AIUsageLog)
class AIUsageLogAdmin(admin.ModelAdmin):
    list_display = ("user", "provider", "operation", "tokens_used", "created_at")
    list_filter = ("provider", "operation")
    search_fields = ("user__email", "provider", "operation")
    readonly_fields = ("id", "created_at")

