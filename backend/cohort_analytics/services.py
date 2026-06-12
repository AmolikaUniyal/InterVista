from collections import Counter, defaultdict
from datetime import datetime

from django.contrib.auth import get_user_model
from django.db.models import Avg, Count, Max, Min, Q
from django.utils.dateparse import parse_date

from evaluation.models import Evaluation
from feedback_report.models import FeedbackReport
from interview_session.models import InterviewSession
from practice_plan.models import PracticePlan, PracticeTask


User = get_user_model()


def _parse_range(params):
    start = parse_date(params.get("start_date", "")) if params.get("start_date") else None
    end = parse_date(params.get("end_date", "")) if params.get("end_date") else None
    return start, end


class AnalyticsService:
    def _session_queryset(self, candidate=None, params=None):
        params = params or {}
        qs = InterviewSession.objects.select_related("candidate", "template", "evaluation").all()
        if candidate:
            qs = qs.filter(candidate=candidate)
        start, end = _parse_range(params)
        if start:
            qs = qs.filter(created_at__date__gte=start)
        if end:
            qs = qs.filter(created_at__date__lte=end)
        domain = params.get("domain")
        difficulty = params.get("difficulty")
        if domain:
            qs = qs.filter(template__domain__iexact=domain)
        if difficulty:
            qs = qs.filter(template__difficulty=difficulty)
        return qs

    def get_candidate_dashboard(self, candidate, params=None):
        sessions = self._session_queryset(candidate=candidate, params=params)
        evaluations = Evaluation.objects.select_related("interview_session").filter(interview_session__candidate=candidate)
        plan = PracticePlan.objects.filter(candidate=candidate).select_related("evaluation").first()
        tasks = PracticeTask.objects.filter(candidate=candidate)

        completed = sessions.filter(status=InterviewSession.Status.COMPLETED)
        scores = evaluations.aggregate(
            avg=Avg("overall_score"),
            high=Max("overall_score"),
            low=Min("overall_score"),
        )

        def trend(field):
            return [
                {"date": item["created_at__date"], "value": item["value"]}
                for item in evaluations.values("created_at__date").annotate(value=Avg(field)).order_by("created_at__date")
            ]

        completion = 0
        if plan:
            completion = plan.completion_percentage
        elif tasks.exists():
            completed_tasks = tasks.filter(status=PracticeTask.Status.COMPLETED).count()
            completion = round((completed_tasks / tasks.count()) * 100, 2)

        return {
            "total_interviews": sessions.count(),
            "completed_interviews": completed.count(),
            "average_score": scores["avg"] or 0,
            "highest_score": scores["high"] or 0,
            "lowest_score": scores["low"] or 0,
            "practice_plan_completion": completion,
            "technical_score_trend": trend("technical_score"),
            "communication_score_trend": trend("communication_score"),
            "confidence_score_trend": trend("confidence_score"),
            "problem_solving_trend": trend("problem_solving_score"),
        }

    def get_admin_dashboard(self, params=None):
        params = params or {}
        sessions = self._session_queryset(params=params)
        evaluations = Evaluation.objects.select_related("interview_session", "rubric")
        start, end = _parse_range(params)
        if start:
            sessions = sessions.filter(created_at__date__gte=start)
            evaluations = evaluations.filter(created_at__date__gte=start)
        if end:
            sessions = sessions.filter(created_at__date__lte=end)
            evaluations = evaluations.filter(created_at__date__lte=end)

        candidate_counts = User.objects.filter(role="candidate").aggregate(
            total=Count("id"),
            active=Count("id", filter=Q(is_active=True)),
        )

        weakness_counter = Counter()
        strength_counter = Counter()
        for evaluation in evaluations:
            weakness_counter.update(evaluation.weaknesses or [])
            strength_counter.update(evaluation.strengths or [])

        top_candidates = (
            evaluations.values("interview_session__candidate__id", "interview_session__candidate__email")
            .annotate(avg_score=Avg("overall_score"))
            .order_by("-avg_score")[:5]
        )

        return {
            "total_candidates": candidate_counts["total"] or 0,
            "active_candidates": candidate_counts["active"] or 0,
            "total_interviews": sessions.count(),
            "completed_interviews": sessions.filter(status=InterviewSession.Status.COMPLETED).count(),
            "average_platform_score": evaluations.aggregate(avg=Avg("overall_score"))["avg"] or 0,
            "most_common_weaknesses": [{"item": item, "count": count} for item, count in weakness_counter.most_common(5)],
            "most_common_strengths": [{"item": item, "count": count} for item, count in strength_counter.most_common(5)],
            "top_performing_candidates": [
                {
                    "candidate_id": item["interview_session__candidate__id"],
                    "email": item["interview_session__candidate__email"],
                    "average_score": item["avg_score"],
                }
                for item in top_candidates
            ],
        }

    def get_performance_trends(self, params=None):
        params = params or {}
        sessions = self._session_queryset(params=params).filter(status=InterviewSession.Status.COMPLETED)
        trend = (
            sessions.values("created_at__date")
            .annotate(average_score=Avg("evaluation__overall_score"))
            .order_by("created_at__date")
        )
        return {"points": [{"date": item["created_at__date"], "average_score": item["average_score"]} for item in trend]}

    def get_domain_performance(self, params=None):
        params = params or {}
        sessions = self._session_queryset(params=params).filter(status=InterviewSession.Status.COMPLETED)
        domain_data = (
            sessions.values("template__domain")
            .annotate(average_score=Avg("evaluation__overall_score"), total=Count("id"))
            .order_by("-total")
        )
        return {"domains": [{"domain": item["template__domain"], "average_score": item["average_score"], "total": item["total"]} for item in domain_data]}

    def get_skill_breakdown(self, params=None):
        params = params or {}
        evaluations = Evaluation.objects.select_related("interview_session")
        if params.get("candidate"):
            evaluations = evaluations.filter(interview_session__candidate_id=params["candidate"])
        skill_counter = Counter()
        for evaluation in evaluations:
            skill_counter.update(evaluation.recommendations or [])
            skill_counter.update(evaluation.strengths or [])
        return {"skills": [{"skill": skill, "count": count} for skill, count in skill_counter.most_common()]}

    def get_completion_metrics(self, params=None):
        plan_qs = PracticePlan.objects.select_related("candidate")
        if params.get("candidate"):
            plan_qs = plan_qs.filter(candidate_id=params["candidate"])
        task_qs = PracticeTask.objects.all()
        if params.get("candidate"):
            task_qs = task_qs.filter(candidate_id=params["candidate"])
        total = task_qs.count()
        completed = task_qs.filter(status=PracticeTask.Status.COMPLETED).count()
        completion_rate = 0
        if total:
            completion_rate = round((completed / total) * 100, 2)
        return {
            "completion_rate": completion_rate,
            "completed_tasks": completed,
            "total_tasks": total,
        }
