from rest_framework.permissions import BasePermission


class IsEvaluationOwnerOrAdmin(BasePermission):
    message = {"code": "forbidden_evaluation", "message": "You do not have access to this evaluation."}

    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or obj.interview_session.candidate_id == request.user.id))


class IsAdminRole(BasePermission):
    message = {"code": "admin_role_required", "message": "Admin role is required."}

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "admin")

