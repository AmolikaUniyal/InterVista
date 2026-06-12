from collections import Counter

from candidate_profile.models import CandidateProfile
from evaluation.models import Evaluation
from practice_plan.models import PracticeTask
from resume_analysis.models import Resume

from .models import Job, JobRecommendation


class JobRecommendationService:
    def calculate_match_score(self, *, candidate, job):
        score = 0

        profile = CandidateProfile.objects.filter(user=candidate).first()
        resume = Resume.objects.filter(candidate=candidate).order_by("-uploaded_at").first()
        evaluation = Evaluation.objects.filter(interview_session__candidate=candidate).order_by("-created_at").first()
        tasks = PracticeTask.objects.filter(candidate=candidate)

        candidate_skills = set((profile.skills or []) if profile else [])
        resume_skills = set((resume.analysis.skills or []) if resume and hasattr(resume, "analysis") else [])
        job_skills = set(job.skills_required or [])

        skill_overlap = len((candidate_skills | resume_skills) & job_skills)
        if job_skills:
            score += min(40, int((skill_overlap / len(job_skills)) * 40))

        if evaluation:
            score += int(float(evaluation.overall_score) / 100 * 20)

        completion = 0
        if tasks.exists():
            completed = tasks.filter(status=PracticeTask.Status.COMPLETED).count()
            completion = (completed / tasks.count()) * 100
        score += int(completion / 100 * 20)

        if profile and profile.target_role and profile.target_role.lower() in job.title.lower():
            score += 20

        return max(0, min(100, score))

    def generate_recommendation_reason(self, *, candidate, job, match_score):
        return f"Match score {match_score} based on skills alignment, profile fit, evaluation performance, and practice progress."

    def recommend_jobs(self, *, candidate):
        jobs = Job.objects.filter(is_active=True)
        recommendations = []
        for job in jobs:
            score = self.calculate_match_score(candidate=candidate, job=job)
            recommendations.append(
                JobRecommendation(
                    candidate=candidate,
                    job=job,
                    match_score=score,
                    reason=self.generate_recommendation_reason(candidate=candidate, job=job, match_score=score),
                )
            )
        return recommendations

