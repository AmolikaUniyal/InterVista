from django.contrib import admin

from .models import CandidateProfile


@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "target_role", "created_at", "updated_at")
    search_fields = ("user__email", "user__username", "target_role")
    readonly_fields = ("id", "created_at", "updated_at")

