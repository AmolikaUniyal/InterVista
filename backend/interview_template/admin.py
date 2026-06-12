from django.contrib import admin

from .models import InterviewTemplate


@admin.register(InterviewTemplate)
class InterviewTemplateAdmin(admin.ModelAdmin):
    list_display = ("title", "domain", "difficulty", "duration", "is_active", "created_at")
    list_filter = ("domain", "difficulty", "is_active")
    search_fields = ("title", "description", "domain", "interview_type")
    readonly_fields = ("id", "created_at", "updated_at")

