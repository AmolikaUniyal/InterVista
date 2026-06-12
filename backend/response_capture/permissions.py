from rest_framework.permissions import BasePermission


class IsResponseOwnerOrAdmin(BasePermission):
    message = {"code": "forbidden_response", "message": "You do not have access to this response."}

    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or obj.interview_session.candidate_id == request.user.id))

