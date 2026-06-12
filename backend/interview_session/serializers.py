from rest_framework import serializers

from interview_template.serializers import InterviewTemplateSerializer
from question_bank.serializers import QuestionSerializer

from .models import InterviewSession


class InterviewSessionCreateSerializer(serializers.Serializer):
    template = serializers.UUIDField()

    def validate_template(self, value):
        from interview_template.models import InterviewTemplate

        try:
            template = InterviewTemplate.objects.get(id=value, is_active=True)
        except InterviewTemplate.DoesNotExist as exc:
            raise serializers.ValidationError(
                {"code": "template_not_found", "message": "Active interview template not found."}
            ) from exc
        return template


class InterviewSessionListSerializer(serializers.ModelSerializer):
    candidate_email = serializers.EmailField(source="candidate.email", read_only=True)
    template_title = serializers.CharField(source="template.title", read_only=True)

    class Meta:
        model = InterviewSession
        fields = (
            "id",
            "candidate_email",
            "template_title",
            "status",
            "started_at",
            "ended_at",
            "duration",
            "overall_score",
            "created_at",
            "updated_at",
        )


class InterviewSessionDetailSerializer(serializers.ModelSerializer):
    candidate_email = serializers.EmailField(source="candidate.email", read_only=True)
    template = serializers.SerializerMethodField()

    class Meta:
        model = InterviewSession
        fields = (
            "id",
            "candidate_email",
            "template",
            "status",
            "started_at",
            "ended_at",
            "duration",
            "overall_score",
            "created_at",
            "updated_at",
        )

    def get_template(self, obj):
        return InterviewTemplateSerializer(obj.template).data


class InterviewSessionQuestionsSerializer(serializers.Serializer):
    questions = QuestionSerializer(many=True)


class InterviewSessionCompleteSerializer(serializers.Serializer):
    overall_score = serializers.DecimalField(max_digits=5, decimal_places=2, required=False, allow_null=True)


class ResponseCreateSerializer(serializers.Serializer):
    question = serializers.UUIDField()
    answer_text = serializers.CharField(required=False, allow_blank=True)
    transcript = serializers.CharField(required=False, allow_blank=True)
    audio_file = serializers.FileField(required=False, allow_null=True)
    video_file = serializers.FileField(required=False, allow_null=True)
    response_time = serializers.IntegerField(required=False, min_value=0)

