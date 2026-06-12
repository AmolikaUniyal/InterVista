from rest_framework.permissions import BasePermission


class IsAnalyticsAdminOrOwner(BasePermission):
    message = {"code": "forbidden_analytics", "message": "You do not have access to this analytics data."}

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or getattr(obj, "candidate_id", None) == request.user.id))

