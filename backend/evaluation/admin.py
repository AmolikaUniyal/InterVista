from django.contrib import admin

from .models import Evaluation, Rubric


@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ("interview_session", "overall_score", "created_at")
    search_fields = ("interview_session__candidate__email",)
    readonly_fields = ("id", "created_at", "updated_at")


@admin.register(Rubric)
class RubricAdmin(admin.ModelAdmin):
    list_display = ("name", "communication_weight", "technical_weight", "confidence_weight", "problem_solving_weight")
    readonly_fields = ("id", "created_at", "updated_at")

