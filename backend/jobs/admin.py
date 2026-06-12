from django.contrib import admin

from .models import Job, JobRecommendation


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "location", "employment_type", "is_active", "created_at")
    list_filter = ("location", "employment_type", "is_active")
    search_fields = ("title", "company", "location", "skills_required")
    readonly_fields = ("id", "created_at", "updated_at")


@admin.register(JobRecommendation)
class JobRecommendationAdmin(admin.ModelAdmin):
    list_display = ("candidate", "job", "match_score", "created_at")
    search_fields = ("candidate__email", "job__title", "reason")
    readonly_fields = ("id", "created_at")

