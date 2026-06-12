from rest_framework.permissions import BasePermission


class IsAdminOrReadOnly(BasePermission):
    message = {"code": "admin_role_required", "message": "Admin role is required."}

    def has_permission(self, request, view):
        if request.method in ("GET", "HEAD", "OPTIONS"):
            return bool(request.user and request.user.is_authenticated)
        return bool(request.user and request.user.is_authenticated and request.user.role == "admin")


class IsJobRecommendationOwnerOrAdmin(BasePermission):
    message = {"code": "forbidden_job_recommendation", "message": "You do not have access to this recommendation."}

    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or obj.candidate_id == request.user.id))

