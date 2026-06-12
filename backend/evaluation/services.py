from decimal import Decimal

from django.db import transaction

from integrations.ai_service import AIService
from interview_session.models import InterviewSession
from response_capture.models import Response

from .models import Evaluation


class EvaluationService:
    def __init__(self, ai_service=None):
        self.ai_service = ai_service or AIService()

    def calculate_scores(self, session, rubric):
        responses = Response.objects.filter(interview_session=session)
        return self.ai_service.evaluate_response(session, responses, rubric)

    def calculate_overall_score(self, rubric, scores):
        weights = [
            rubric.communication_weight,
            rubric.technical_weight,
            rubric.confidence_weight,
            rubric.problem_solving_weight,
        ]
        values = [
            scores["communication_score"],
            scores["technical_score"],
            scores["confidence_score"],
            scores["problem_solving_score"],
        ]
        total = sum(Decimal(str(score)) * Decimal(weight) for score, weight in zip(values, weights))
        return (total / Decimal("100")).quantize(Decimal("0.01"))

    def generate_summary(self, session, scores):
        return self.ai_service.summarize_session(session)

    def identify_strengths(self, scores):
        strengths = []
        if scores["technical_score"] >= 80:
            strengths.append("Strong technical performance")
        if scores["communication_score"] >= 80:
            strengths.append("Clear communication")
        if scores["confidence_score"] >= 80:
            strengths.append("Confident delivery")
        if scores["problem_solving_score"] >= 80:
            strengths.append("Good problem solving")
        return strengths

    def identify_weaknesses(self, scores):
        weaknesses = []
        if scores["technical_score"] < 70:
            weaknesses.append("Technical depth needs work")
        if scores["communication_score"] < 70:
            weaknesses.append("Communication needs improvement")
        if scores["confidence_score"] < 70:
            weaknesses.append("Confidence can be stronger")
        if scores["problem_solving_score"] < 70:
            weaknesses.append("Problem solving needs practice")
        return weaknesses

    @transaction.atomic
    def generate_evaluation(self, session, rubric):
        if session.status != InterviewSession.Status.COMPLETED:
            raise ValueError("Evaluation can only be generated for completed sessions.")

        scores = self.calculate_scores(session, rubric)
        overall_score = self.calculate_overall_score(rubric, scores)
        summary = self.generate_summary(session, scores)
        strengths = self.identify_strengths(scores)
        weaknesses = self.identify_weaknesses(scores)

        evaluation, _ = Evaluation.objects.update_or_create(
            interview_session=session,
            defaults={
                "rubric": rubric,
                "communication_score": scores["communication_score"],
                "technical_score": scores["technical_score"],
                "confidence_score": scores["confidence_score"],
                "problem_solving_score": scores["problem_solving_score"],
                "overall_score": overall_score,
                "ai_summary": summary,
                "strengths": strengths,
                "weaknesses": weaknesses,
                "recommendations": [],
            },
        )
        return evaluation

