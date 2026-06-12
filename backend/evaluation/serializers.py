from rest_framework import serializers

from .models import Evaluation, Rubric


class RubricSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rubric
        fields = (
            "id",
            "name",
            "description",
            "communication_weight",
            "technical_weight",
            "confidence_weight",
            "problem_solving_weight",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

    def validate(self, attrs):
        total = (
            attrs.get("communication_weight", getattr(self.instance, "communication_weight", 0))
            + attrs.get("technical_weight", getattr(self.instance, "technical_weight", 0))
            + attrs.get("confidence_weight", getattr(self.instance, "confidence_weight", 0))
            + attrs.get("problem_solving_weight", getattr(self.instance, "problem_solving_weight", 0))
        )
        if total != 100:
            raise serializers.ValidationError(
                {"weights": {"code": "invalid_rubric_weights", "message": "Rubric weights must total 100."}}
            )
        return attrs


class EvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evaluation
        fields = (
            "id",
            "interview_session",
            "rubric",
            "communication_score",
            "technical_score",
            "confidence_score",
            "problem_solving_score",
            "overall_score",
            "ai_summary",
            "strengths",
            "weaknesses",
            "recommendations",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class EvaluationRunSerializer(serializers.Serializer):
    interview_session = serializers.UUIDField()
    rubric = serializers.UUIDField()

