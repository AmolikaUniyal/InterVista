from rest_framework import serializers

from .models import PracticePlan, PracticeTask


class PracticeTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = PracticeTask
        fields = (
            "id",
            "candidate",
            "evaluation",
            "title",
            "description",
            "category",
            "priority",
            "status",
            "due_date",
            "estimated_hours",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "candidate", "evaluation", "created_at", "updated_at")


class PracticePlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = PracticePlan
        fields = (
            "id",
            "candidate",
            "evaluation",
            "overall_goal",
            "completion_percentage",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "candidate", "evaluation", "completion_percentage", "created_at", "updated_at")


class PracticePlanDetailSerializer(PracticePlanSerializer):
    tasks = serializers.SerializerMethodField()

    class Meta(PracticePlanSerializer.Meta):
        fields = PracticePlanSerializer.Meta.fields + ("tasks",)

    def get_tasks(self, obj):
        return PracticeTaskSerializer(obj.evaluation.practice_tasks.all(), many=True).data
