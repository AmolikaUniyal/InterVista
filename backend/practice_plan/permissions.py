from rest_framework.permissions import BasePermission


class IsPracticeOwnerOrAdmin(BasePermission):
    message = {"code": "forbidden_practice_plan", "message": "You do not have access to this resource."}

    def has_object_permission(self, request, view, obj):
        owner = getattr(obj, "candidate_id", None)
        if owner is None and hasattr(obj, "practice_plan"):
            owner = obj.practice_plan.candidate_id
        if owner is None and hasattr(obj, "evaluation"):
            owner = obj.evaluation.interview_session.candidate_id
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or owner == request.user.id))


class CanUpdateOwnPracticeTask(BasePermission):
    message = {"code": "forbidden_practice_task", "message": "You do not have access to this task."}

    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.user.role == "admin":
            return True
        if obj.candidate_id != request.user.id:
            return False
        if request.method in {"PUT", "PATCH"}:
            return True
        return request.method in {"GET", "HEAD", "OPTIONS"}
