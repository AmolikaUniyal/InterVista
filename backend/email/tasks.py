from celery import shared_task
from django.contrib.auth import get_user_model


User = get_user_model()


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def send_feedback_email(self, user_id):
    user = User.objects.filter(id=user_id).first()
    return {"sent": bool(user), "user_id": str(user_id), "template": "feedback"}


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def send_interview_completion_email(self, user_id):
    user = User.objects.filter(id=user_id).first()
    return {"sent": bool(user), "user_id": str(user_id), "template": "interview_completion"}

