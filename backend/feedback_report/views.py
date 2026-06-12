from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from evaluation.models import Evaluation
from evaluation.permissions import IsEvaluationOwnerOrAdmin
from .models import FeedbackReport
from .permissions import IsFeedbackOwnerOrAdmin
from .serializers import FeedbackReportSerializer
from .services import FeedbackReportService


class FeedbackReportDetailView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request, session_id):
        report = get_object_or_404(FeedbackReport, interview_session_id=session_id)
        if request.user.role != "admin" and report.interview_session.candidate_id != request.user.id:
            return Response({"code": "forbidden_feedback", "message": "You do not have access to this feedback report."}, status=403)
        return Response(FeedbackReportSerializer(report).data)


class FeedbackReportDownloadView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request, pk):
        report = get_object_or_404(FeedbackReport, pk=pk)
        if request.user.role != "admin" and report.interview_session.candidate_id != request.user.id:
            return Response({"code": "forbidden_feedback", "message": "You do not have access to this feedback report."}, status=403)
        return HttpResponse(report.generated_report, content_type="text/plain")

