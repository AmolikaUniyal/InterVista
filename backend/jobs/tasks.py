from celery import shared_task
from django.contrib.auth import get_user_model

from .services import JobRecommendationService


User = get_user_model()


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def generate_job_recommendations(self, candidate_id):
    candidate = User.objects.filter(id=candidate_id).first()
    if not candidate:
        return {"candidate_id": str(candidate_id), "status": "missing"}
    recommendations = JobRecommendationService().recommend_jobs(candidate=candidate)
    saved = []
    for recommendation in recommendations:
        obj, _ = recommendation.__class__.objects.update_or_create(
            candidate=recommendation.candidate,
            job=recommendation.job,
            defaults={"match_score": recommendation.match_score, "reason": recommendation.reason},
        )
        saved.append(str(obj.id))
    return {"candidate_id": str(candidate_id), "recommendations": saved}

