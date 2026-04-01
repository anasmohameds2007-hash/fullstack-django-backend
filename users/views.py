import base64
import json
import logging

from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.conf import settings
from rest_framework_simplejwt.tokens import RefreshToken
from google.oauth2 import id_token as google_id_token
from google.auth.transport import requests as google_requests

from .serializers import UserRegisterSerializer, UserLoginSerializer, UserSerializer
from .models import UserProfile

logger = logging.getLogger(__name__)


def _unsafe_jwt_payload(token):
    """Decode JWT payload without verification (debug / mismatch hints only)."""
    try:
        parts = str(token).strip().split(".")
        if len(parts) != 3:
            return None
        pad = 4 - len(parts[1]) % 4
        b64 = parts[1] + ("=" * pad if pad != 4 else "")
        return json.loads(base64.urlsafe_b64decode(b64.encode("ascii")))
    except (ValueError, json.JSONDecodeError, TypeError):
        return None


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def register(self, request):
        """
        Register a new user
        POST /api/auth/users/register/
        """
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    'user': UserSerializer(user).data,
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                    'message': 'User registered successfully'
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login(self, request):
        """
        Login user and get JWT tokens
        POST /api/auth/users/login/
        """
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']

            user = authenticate(username=username, password=password)
            if user is None:
                return Response(
                    {'error': 'Invalid credentials'},
                    status=status.HTTP_401_UNAUTHORIZED
                )

            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    'user': UserSerializer(user).data,
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                    'message': 'Login successful'
                },
                status=status.HTTP_200_OK
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[AllowAny], url_path='google')
    def google(self, request):
        """
        Sign in with Google (verify GIS ID token, issue JWT).
        POST /api/auth/users/google/
        Body: { "id_token": "<credential JWT>" } or { "credential": "<same>" }
        """
        client_id = (getattr(settings, "GOOGLE_OAUTH_CLIENT_ID", "") or "").strip()
        if not client_id:
            return Response(
                {'error': 'Google OAuth is not configured on the server'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        raw = request.data.get("id_token") or request.data.get("credential")
        if not raw:
            return Response({'error': 'id_token is required'}, status=status.HTTP_400_BAD_REQUEST)

        raw = str(raw).strip()
        try:
            idinfo = google_id_token.verify_oauth2_token(
                raw,
                google_requests.Request(),
                client_id,
                clock_skew_in_seconds=60,
            )
        except ValueError as exc:
            logger.warning("Google ID token verify failed: %s", exc)
            payload = _unsafe_jwt_payload(raw) if settings.DEBUG else None
            aud = (payload or {}).get("aud")
            err = {
                "error": "Invalid or expired Google token",
            }
            if settings.DEBUG:
                err["detail"] = str(exc)
                err["hint"] = (
                    "GOOGLE_OAUTH_CLIENT_ID in backend/.env must exactly match "
                    "REACT_APP_GOOGLE_CLIENT_ID (Web client ID from Google Cloud)."
                )
                if aud is not None:
                    err["token_audience"] = aud
                    err["expected_audience"] = client_id
            return Response(err, status=status.HTTP_401_UNAUTHORIZED)

        if not idinfo.get('email'):
            return Response(
                {'error': 'Google did not return an email address'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        email = idinfo['email'].strip().lower()
        if not idinfo.get('email_verified', True):
            return Response(
                {'error': 'Google email is not verified'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = User.objects.filter(email__iexact=email).first()
        if user is None:
            user = User(
                username=email,
                email=email,
                first_name=(idinfo.get('given_name') or '')[:150],
                last_name=(idinfo.get('family_name') or '')[:150],
            )
            user.set_unusable_password()
            user.save()
            UserProfile.objects.get_or_create(user=user)
        else:
            UserProfile.objects.get_or_create(user=user)

        refresh = RefreshToken.for_user(user)
        return Response(
            {
                'user': UserSerializer(user).data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'message': 'Login successful',
            },
            status=status.HTTP_200_OK,
        )

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def me(self, request):
        """
        Get current user profile
        GET /api/auth/users/me/
        """
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        """
        Logout user (token invalidation on client side)
        POST /api/auth/users/logout/
        """
        return Response(
            {'message': 'Logout successful. Please delete the token on client side.'},
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def change_password(self, request):
        """
        Change user password
        POST /api/auth/users/change_password/
        """
        user = request.user
        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')
        new_password2 = request.data.get('new_password2')

        if not user.check_password(old_password):
            return Response(
                {'error': 'Old password is incorrect'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if new_password != new_password2:
            return Response(
                {'error': 'New passwords do not match'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user.set_password(new_password)
        user.save()
        return Response(
            {'message': 'Password changed successfully'},
            status=status.HTTP_200_OK
        )
