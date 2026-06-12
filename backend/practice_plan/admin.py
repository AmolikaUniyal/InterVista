from django.contrib import admin

from .models import PracticePlan, PracticeTask


@admin.register(PracticePlan)
class PracticePlanAdmin(admin.ModelAdmin):
    list_display = ("candidate", "evaluation", "completion_percentage", "created_at")
    search_fields = ("candidate__email",)
    readonly_fields = ("id", "created_at", "updated_at")


@admin.register(PracticeTask)
class PracticeTaskAdmin(admin.ModelAdmin):
    list_display = ("candidate", "title", "priority", "status", "due_date")
    list_filter = ("priority", "status", "category")
    search_fields = ("title", "description", "candidate__email")
    readonly_fields = ("id", "created_at", "updated_at")

