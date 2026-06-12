from pathlib import Path

from rest_framework import serializers

from question_bank.models import Question

from .models import Response

MAX_RESPONSE_FILE_SIZE = 25 * 1024 * 1024
ALLOWED_AUDIO_EXTENSIONS = {".mp3", ".wav"}
ALLOWED_VIDEO_EXTENSIONS = {".mp4", ".mov"}


class ResponseCreateSerializer(serializers.Serializer):
    question = serializers.UUIDField()
    answer_text = serializers.CharField(required=False, allow_blank=True)
    transcript = serializers.CharField(required=False, allow_blank=True)
    audio_file = serializers.FileField(required=False, allow_null=True)
    video_file = serializers.FileField(required=False, allow_null=True)
    response_time = serializers.IntegerField(required=False, min_value=0)

    def validate_question(self, value):
        try:
            return Question.objects.get(id=value)
        except Question.DoesNotExist as exc:
            raise serializers.ValidationError(
                {"code": "question_not_found", "message": "Question not found."}
            ) from exc

    def _validate_file(self, file_obj, allowed_extensions, code_prefix):
        if not file_obj:
            return file_obj
        extension = Path(file_obj.name).suffix.lower()
        if extension not in allowed_extensions:
            raise serializers.ValidationError(
                {"code": f"invalid_{code_prefix}_type", "message": f"{code_prefix.capitalize()} file type is not allowed."}
            )
        if file_obj.size > MAX_RESPONSE_FILE_SIZE:
            raise serializers.ValidationError(
                {"code": f"{code_prefix}_too_large", "message": f"{code_prefix.capitalize()} file must not exceed 25 MB."}
            )
        return file_obj

    def validate_audio_file(self, value):
        return self._validate_file(value, ALLOWED_AUDIO_EXTENSIONS, "audio")

    def validate_video_file(self, value):
        return self._validate_file(value, ALLOWED_VIDEO_EXTENSIONS, "video")


class ResponseDetailSerializer(serializers.ModelSerializer):
    question_text = serializers.CharField(source="question.question_text", read_only=True)

    class Meta:
        model = Response
        fields = (
            "id",
            "interview_session",
            "question",
            "question_text",
            "answer_text",
            "transcript",
            "audio_file",
            "video_file",
            "response_time",
            "created_at",
            "updated_at",
        )

