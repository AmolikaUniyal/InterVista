from rest_framework import serializers

from .models import FeedbackReport


class FeedbackReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = FeedbackReport
        fields = (
            "id",
            "interview_session",
            "evaluation",
            "generated_report",
            "strengths",
            "weaknesses",
            "recommendations",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields

