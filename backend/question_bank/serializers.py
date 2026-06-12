from rest_framework import serializers

from .models import Question


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = (
            "id",
            "interview_template",
            "question_text",
            "question_type",
            "difficulty",
            "expected_answer",
            "tags",
            "is_active",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_tags(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError(
                {"code": "invalid_tags", "message": "Tags must be a list."}
            )
        return value

