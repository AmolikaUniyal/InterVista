from rest_framework.permissions import BasePermission


class IsResumeOwnerOrAdmin(BasePermission):
    message = {"code": "forbidden_resume", "message": "You do not have access to this resume."}

    def has_object_permission(self, request, view, obj):
        owner_id = getattr(obj, "candidate_id", None)
        if owner_id is None and hasattr(obj, "resume"):
            owner_id = obj.resume.candidate_id
        return bool(request.user and request.user.is_authenticated and (request.user.role == "admin" or owner_id == request.user.id))

