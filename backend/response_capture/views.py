from rest_framework import permissions, status, viewsets
from rest_framework.response import Response

from .models import Response as InterviewResponse
from .permissions import IsResponseOwnerOrAdmin
from .serializers import ResponseDetailSerializer


class ResponseViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ResponseDetailSerializer
    permission_classes = (permissions.IsAuthenticated, IsResponseOwnerOrAdmin)

    def get_queryset(self):
        user = self.request.user
        queryset = InterviewResponse.objects.select_related("interview_session", "question").order_by("-created_at")
        if user.role != "admin":
            queryset = queryset.filter(interview_session__candidate=user)
        return queryset

