from rest_framework.permissions import BasePermission


class IsFeedbackOwnerOrAdmin(BasePermission):
    message = {"code": "forbidden_feedback", "message": "You do not have access to this feedback report."}

    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or obj.interview_session.candidate_id == request.user.id))

