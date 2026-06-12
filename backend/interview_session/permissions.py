from rest_framework.permissions import BasePermission


class IsSessionOwnerOrAdmin(BasePermission):
    message = {"code": "forbidden_session", "message": "You do not have access to this session."}

    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or obj.candidate_id == request.user.id))

