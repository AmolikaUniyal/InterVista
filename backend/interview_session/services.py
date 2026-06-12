from datetime import timedelta

from django.utils import timezone

from question_bank.models import Question

from .models import InterviewSession


class InterviewSessionService:
    @staticmethod
    def start_session(*, candidate, template):
        session = InterviewSession.objects.create(
            candidate=candidate,
            template=template,
            status=InterviewSession.Status.ACTIVE,
            started_at=timezone.now(),
        )
        return session

    @staticmethod
    def complete_session(session, overall_score=None):
        now = timezone.now()
        session.ended_at = now
        session.status = InterviewSession.Status.COMPLETED
        session.overall_score = overall_score
        session.duration = InterviewSessionService.calculate_duration(session.started_at, now)
        session.save(update_fields=["status", "ended_at", "duration", "overall_score", "updated_at"])
        return session

    @staticmethod
    def get_session_questions(session):
        return Question.objects.filter(interview_template=session.template, is_active=True).order_by("created_at")

    @staticmethod
    def calculate_duration(started_at, ended_at):
        if not started_at or not ended_at:
            return None
        delta = ended_at - started_at
        return max(1, int(delta.total_seconds() // 60) or 1)

