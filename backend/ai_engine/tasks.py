from celery import shared_task

from interview_session.models import InterviewSession

from backend.email.tasks import send_feedback_email

from .services import EvaluationService, FeedbackGenerationService


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def run_ai_evaluation(self, interview_session_id):
    session = InterviewSession.objects.filter(id=interview_session_id).select_related("candidate").first()
    if not session:
        return {"session_id": str(interview_session_id), "status": "missing"}
    result = EvaluationService().evaluate_session(session_id=session.id)
    send_feedback_email.delay(session.candidate_id)
    return {"session_id": str(session.id), "result": result}


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def generate_feedback(self, response_id):
    return {"response_id": str(response_id), "result": FeedbackGenerationService().generate_feedback_report(session_id=response_id)}
