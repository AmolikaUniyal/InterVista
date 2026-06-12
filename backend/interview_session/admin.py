from django.contrib import admin

from .models import InterviewSession


@admin.register(InterviewSession)
class InterviewSessionAdmin(admin.ModelAdmin):
    list_display = ("candidate", "template", "status", "started_at", "ended_at", "duration", "overall_score")
    list_filter = ("status", "template__domain")
    search_fields = ("candidate__email", "template__title")
    readonly_fields = ("id", "created_at", "updated_at")

