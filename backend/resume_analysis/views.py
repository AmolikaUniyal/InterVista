from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema, extend_schema_view

from .models import Resume, ResumeAnalysis
from .permissions import IsResumeOwnerOrAdmin
from .serializers import ResumeAnalysisSerializer, ResumeSerializer, ResumeUploadSerializer
from .services import ResumeService
from .tasks import parse_resume


@extend_schema_view(
    list=extend_schema(tags=["Resume Analysis"], responses={200: ResumeSerializer}),
    retrieve=extend_schema(tags=["Resume Analysis"], responses={200: ResumeSerializer}),
    analysis=extend_schema(tags=["Resume Analysis"], responses={200: ResumeAnalysisSerializer}),
)
class ResumeViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ResumeSerializer
    permission_classes = (permissions.IsAuthenticated, IsResumeOwnerOrAdmin)

    def get_queryset(self):
        user = self.request.user
        queryset = Resume.objects.select_related("candidate").order_by("-uploaded_at")
        if user.role != "admin":
            queryset = queryset.filter(candidate=user)
        return queryset

    @action(detail=True, methods=["get"], url_path="analysis")
    def analysis(self, request, pk=None):
        resume = self.get_object()
        analysis = getattr(resume, "analysis", None)
        if not analysis:
            analysis = ResumeService.analyze_resume(resume)
        return Response(ResumeAnalysisSerializer(analysis).data)


class ResumeUploadView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    @extend_schema(
        tags=["Resume Analysis"],
        request=ResumeUploadSerializer,
        responses={
            201: OpenApiResponse(response=ResumeAnalysisSerializer, description="Resume uploaded and analyzed"),
            400: OpenApiResponse(description="Validation error"),
        },
        examples=[
            OpenApiExample(
                "Upload",
                value={"file": "<binary file>"},
                request_only=True,
            )
        ],
    )
    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        resume = ResumeService.upload_resume(candidate=request.user, file_obj=serializer.validated_data["file"])
        task = parse_resume.delay(str(resume.id))
        return Response(
            {
                "resume": ResumeSerializer(resume).data,
                "task_id": task.id,
                "status": "queued",
            },
            status=status.HTTP_202_ACCEPTED,
        )
