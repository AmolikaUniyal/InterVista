from celery import shared_task

from interview_session.models import InterviewSession

from backend.email.tasks import send_interview_completion_email

from .models import Evaluation, Rubric
from .services import EvaluationService


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def evaluate_interview(self, session_id):
    session = InterviewSession.objects.filter(id=session_id).select_related("candidate").first()
    if not session:
        return {"session_id": str(session_id), "status": "missing"}
    evaluation = EvaluationService().generate_evaluation(session, Rubric.objects.first())
    send_interview_completion_email.delay(session.candidate_id)
    return {"session_id": str(session_id), "evaluation_id": str(evaluation.id)}


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def compute_scores(self, session_id):
    evaluation = Evaluation.objects.filter(interview_session_id=session_id).first()
    return {"session_id": str(session_id), "scores": {
        "communication": str(evaluation.communication_score) if evaluation else None,
        "technical": str(evaluation.technical_score) if evaluation else None,
        "confidence": str(evaluation.confidence_score) if evaluation else None,
        "problem_solving": str(evaluation.problem_solving_score) if evaluation else None,
        "overall": str(evaluation.overall_score) if evaluation else None,
    }}
