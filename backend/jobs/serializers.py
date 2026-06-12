from rest_framework import serializers

from .models import Job, JobRecommendation


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = (
            "id",
            "title",
            "company",
            "location",
            "employment_type",
            "experience_required",
            "skills_required",
            "description",
            "application_url",
            "is_active",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")


class JobRecommendationSerializer(serializers.ModelSerializer):
    job = JobSerializer(read_only=True)

    class Meta:
        model = JobRecommendation
        fields = ("id", "candidate", "job", "match_score", "reason", "created_at")
        read_only_fields = fields

