from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    message = {"code": "admin_role_required", "message": "Admin role is required."}

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == "admin")

