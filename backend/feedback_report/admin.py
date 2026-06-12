from django.contrib import admin

from .models import FeedbackReport


@admin.register(FeedbackReport)
class FeedbackReportAdmin(admin.ModelAdmin):
    list_display = ("interview_session", "evaluation", "created_at")
    search_fields = ("interview_session__candidate__email",)
    readonly_fields = ("id", "created_at", "updated_at")

