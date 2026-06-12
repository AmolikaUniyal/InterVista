from django.contrib import admin

from .models import Resume, ResumeAnalysis


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("candidate", "original_filename", "file_size", "uploaded_at")
    search_fields = ("candidate__email", "original_filename")
    readonly_fields = ("id", "uploaded_at")


@admin.register(ResumeAnalysis)
class ResumeAnalysisAdmin(admin.ModelAdmin):
    list_display = ("resume", "ats_score", "experience_level", "created_at")
    search_fields = ("resume__original_filename",)
    readonly_fields = ("id", "created_at", "updated_at")

