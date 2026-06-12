from django.contrib import admin

from .models import Question


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_text", "question_type", "difficulty", "is_active", "created_at")
    list_filter = ("question_type", "difficulty", "is_active")
    search_fields = ("question_text", "expected_answer", "tags")
    readonly_fields = ("id", "created_at", "updated_at")

