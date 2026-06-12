from django.contrib import admin

from .models import Response


@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ("interview_session", "question", "response_time", "created_at")
    search_fields = ("interview_session__candidate__email", "question__question_text")
    readonly_fields = ("id", "created_at", "updated_at")

