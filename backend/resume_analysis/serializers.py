from rest_framework import serializers

from .models import Resume, ResumeAnalysis


class ResumeUploadSerializer(serializers.Serializer):
    file = serializers.FileField()

    def validate_file(self, value):
        from pathlib import Path

        allowed_extensions = {".pdf", ".docx"}
        extension = Path(value.name).suffix.lower()
        if extension not in allowed_extensions:
            raise serializers.ValidationError(
                {"code": "invalid_resume_type", "message": "Resume must be a PDF or DOCX file."}
            )
        if value.size > 10 * 1024 * 1024:
            raise serializers.ValidationError(
                {"code": "resume_too_large", "message": "Resume must not exceed 10 MB."}
            )
        return value


class ResumeSerializer(serializers.ModelSerializer):
    has_analysis = serializers.SerializerMethodField()

    class Meta:
        model = Resume
        fields = ("id", "candidate", "file", "original_filename", "file_size", "uploaded_at", "has_analysis")
        read_only_fields = ("id", "candidate", "original_filename", "file_size", "uploaded_at", "has_analysis")

    def get_has_analysis(self, obj):
        return hasattr(obj, "analysis")


class ResumeAnalysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResumeAnalysis
        fields = (
            "id",
            "resume",
            "extracted_text",
            "skills",
            "strengths",
            "weaknesses",
            "experience_level",
            "education_summary",
            "ats_score",
            "improvement_suggestions",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields

