from django.db import transaction

from integrations.ai_service import AIService

from .models import FeedbackReport


class FeedbackReportService:
    def __init__(self, ai_service=None):
        self.ai_service = ai_service or AIService()

    def create_recommendations(self, evaluation):
        feedback = self.ai_service.generate_feedback(evaluation)
        return feedback["recommendations"]

    def build_feedback_document(self, evaluation, recommendations):
        return self.ai_service.generate_feedback(evaluation)["generated_report"]

    @transaction.atomic
    def generate_report(self, evaluation):
        feedback = self.ai_service.generate_feedback(evaluation)
        return FeedbackReport.objects.update_or_create(
            evaluation=evaluation,
            defaults={
                "interview_session": evaluation.interview_session,
                "generated_report": feedback["generated_report"],
                "strengths": evaluation.strengths,
                "weaknesses": evaluation.weaknesses,
                "recommendations": feedback["recommendations"],
            },
        )[0]

