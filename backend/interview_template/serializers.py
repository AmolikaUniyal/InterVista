from rest_framework import serializers

from .models import InterviewTemplate


class InterviewTemplateSerializer(serializers.ModelSerializer):
    questions = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        model = InterviewTemplate
        fields = (
            "id",
            "title",
            "description",
            "domain",
            "difficulty",
            "duration",
            "interview_type",
            "is_active",
            "questions",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

