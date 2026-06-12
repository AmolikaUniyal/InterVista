from celery import shared_task

from .models import Resume
from .services import ResumeService


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def parse_resume(self, resume_id):
    resume = Resume.objects.filter(id=resume_id).first()
    if not resume:
        return {"resume_id": str(resume_id), "status": "missing"}
    analysis = ResumeService.analyze_resume(resume)
    return {"resume_id": str(resume_id), "analysis_id": str(analysis.id)}


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def extract_skills(self, resume_id):
    resume = Resume.objects.filter(id=resume_id).first()
    if not resume:
        return {"resume_id": str(resume_id), "skills": []}
    analysis = ResumeService.analyze_resume(resume)
    return {"resume_id": str(resume_id), "skills": analysis.skills}


@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3}, retry_backoff=True, retry_jitter=True)
def calculate_ats_score(self, resume_id):
    resume = Resume.objects.filter(id=resume_id).first()
    if not resume:
        return {"resume_id": str(resume_id), "ats_score": 0}
    analysis = ResumeService.analyze_resume(resume)
    return {"resume_id": str(resume_id), "ats_score": str(analysis.ats_score)}

