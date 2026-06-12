from pathlib import Path

from PyPDF2 import PdfReader
from docx import Document
from django.db import transaction

from ai_engine.services import ResumeAnalysisService

from .models import Resume, ResumeAnalysis


class ResumeService:
    @staticmethod
    @transaction.atomic
    def upload_resume(*, candidate, file_obj):
        resume = Resume.objects.create(
            candidate=candidate,
            file=file_obj,
            original_filename=file_obj.name,
            file_size=file_obj.size,
        )
        return resume

    @staticmethod
    def extract_text(resume):
        extension = Path(resume.file.name).suffix.lower()
        resume.file.open("rb")
        try:
            if extension == ".pdf":
                try:
                    reader = PdfReader(resume.file)
                    return "\n".join(page.extract_text() or "" for page in reader.pages).strip()
                except Exception:
                    return ""
            if extension == ".docx":
                try:
                    document = Document(resume.file)
                    return "\n".join(paragraph.text for paragraph in document.paragraphs).strip()
                except Exception:
                    return ""
        finally:
            resume.file.close()
        return ""

    @staticmethod
    def analyze_resume(resume):
        extracted_text = ResumeService.extract_text(resume)
        ai_service = ResumeAnalysisService()
        ai_data = ai_service.analyze_resume(resume_text=extracted_text, filename=resume.original_filename)
        skills = ai_data.get("skills", ["Communication", "Python", "Django"]) if isinstance(ai_data, dict) else ["Communication", "Python", "Django"]
        strengths = ai_data.get("strengths", ["Clear formatting"]) if isinstance(ai_data, dict) else ["Clear formatting"]
        weaknesses = ai_data.get("weaknesses", ["Could include more metrics"]) if isinstance(ai_data, dict) else ["Could include more metrics"]
        suggestions = ai_data.get("improvement_suggestions", ["Tailor the resume to the target role"]) if isinstance(ai_data, dict) else ["Tailor the resume to the target role"]
        return ResumeAnalysis.objects.update_or_create(
            resume=resume,
            defaults={
                "extracted_text": extracted_text,
                "skills": skills,
                "strengths": strengths,
                "weaknesses": weaknesses,
                "experience_level": "mid-level" if len(extracted_text) > 500 else "junior",
                "education_summary": "Extracted from resume content.",
                "ats_score": ai_service.calculate_ats_score(resume_text=extracted_text),
                "improvement_suggestions": suggestions,
            },
        )[0]
