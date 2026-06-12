from rest_framework import permissions, status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import CandidateProfileSerializer, ResumeUploadSerializer
from .services import CandidateProfileService


class CandidateProfileView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request):
        profile = CandidateProfileService.get_or_create_for_user(request.user)
        serializer = CandidateProfileSerializer(profile)
        return Response(serializer.data)

    def put(self, request):
        profile = CandidateProfileService.get_or_create_for_user(request.user)
        serializer = CandidateProfileSerializer(profile, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        profile = CandidateProfileService.update_profile(request.user, serializer.validated_data)
        return Response(CandidateProfileSerializer(profile).data)


class ResumeUploadView(APIView):
    permission_classes = (permissions.IsAuthenticated,)
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        profile = CandidateProfileService.upload_resume(
            request.user,
            serializer.validated_data["resume"],
        )
        return Response(CandidateProfileSerializer(profile).data, status=status.HTTP_200_OK)

