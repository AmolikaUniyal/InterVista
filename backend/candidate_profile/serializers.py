from pathlib import Path

from rest_framework import serializers

from .models import CandidateProfile


MAX_RESUME_SIZE_BYTES = 5 * 1024 * 1024
ALLOWED_RESUME_EXTENSIONS = {".pdf", ".doc", ".docx"}
ALLOWED_RESUME_CONTENT_TYPES = {
    "application/pdf",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}


class CandidateProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source="user.email", read_only=True)
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = CandidateProfile
        fields = (
            "id",
            "user",
            "email",
            "username",
            "resume",
            "skills",
            "education",
            "experience",
            "target_role",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "user", "email", "username", "resume", "created_at", "updated_at")

    def validate_skills(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError(
                {"code": "invalid_skills", "message": "Skills must be a list."}
            )
        return value


class ResumeUploadSerializer(serializers.Serializer):
    resume = serializers.FileField()

    def validate_resume(self, value):
        extension = Path(value.name).suffix.lower()
        content_type = getattr(value, "content_type", "")

        if extension not in ALLOWED_RESUME_EXTENSIONS:
            raise serializers.ValidationError(
                {"code": "invalid_resume_type", "message": "Resume must be a PDF, DOC, or DOCX file."}
            )

        if content_type and content_type not in ALLOWED_RESUME_CONTENT_TYPES:
            raise serializers.ValidationError(
                {"code": "invalid_resume_content_type", "message": "Resume content type is not supported."}
            )

        if value.size > MAX_RESUME_SIZE_BYTES:
            raise serializers.ValidationError(
                {"code": "resume_too_large", "message": "Resume file size must not exceed 5 MB."}
            )

        return value

