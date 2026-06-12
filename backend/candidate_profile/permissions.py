from rest_framework.permissions import BasePermission


class IsCandidate(BasePermission):
    message = {"code": "candidate_role_required", "message": "Candidate role is required."}

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == "candidate"
        )

