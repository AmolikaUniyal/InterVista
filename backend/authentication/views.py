from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.utils import OpenApiExample, OpenApiResponse, extend_schema

from .serializers import (
    ChangePasswordSerializer,
    LoginSerializer,
    LogoutSerializer,
    RegisterSerializer,
    TokenPairSerializer,
    UserSerializer,
)


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = (permissions.AllowAny,)

    @extend_schema(
        tags=["Authentication"],
        request=RegisterSerializer,
        responses={
            201: OpenApiResponse(response=TokenPairSerializer, description="User created"),
            400: OpenApiResponse(description="Validation error"),
        },
        examples=[
            OpenApiExample(
                "Register",
                value={
                    "email": "candidate@example.com",
                    "username": "candidate",
                    "first_name": "Ada",
                    "last_name": "Lovelace",
                    "role": "candidate",
                    "password": "StrongPass123!",
                    "password_confirm": "StrongPass123!",
                },
                request_only=True,
            )
        ],
    )
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(TokenPairSerializer.for_user(user), status=status.HTTP_201_CREATED)


class LoginView(APIView):
    permission_classes = (permissions.AllowAny,)

    @extend_schema(
        tags=["Authentication"],
        request=LoginSerializer,
        responses={200: OpenApiResponse(response=TokenPairSerializer, description="JWT token pair")},
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        return Response(TokenPairSerializer.for_user(serializer.validated_data["user"]))


class LogoutView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    @extend_schema(tags=["Authentication"], request=LogoutSerializer, responses={204: OpenApiResponse(description="Logged out")})
    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        return self.request.user

    @extend_schema(tags=["Authentication"], responses={200: UserSerializer})
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @extend_schema(tags=["Authentication"], request=UserSerializer, responses={200: UserSerializer})
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)


class ChangePasswordView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    @extend_schema(tags=["Authentication"], request=ChangePasswordSerializer, responses={200: OpenApiResponse(description="Password changed")})
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail": {"code": "password_changed", "message": "Password changed successfully."}})


class RefreshTokenView(TokenRefreshView):
    permission_classes = (permissions.AllowAny,)
