from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.views import TokenObtainPairView
from .tokens import CustomTokenObtainPairSerializer

User = get_user_model()

class CustomerRegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        data = request.data

        # Basic validation
        if not data.get("username") or not data.get("password"):
            return Response({"error": "Username and password are required"}, status=400)

        if User.objects.filter(username=data["username"]).exists():
            return Response({"error": "Username already exists"}, status=400)

        # Create customer user
        user = User.objects.create_user(
            username=data["username"],
            password=data["password"],
            email=data.get("email", ""),
            is_customer=True,
        )


        refresh = RefreshToken.for_user(user)

        return Response({
            "user": user.username,
            "is_customer": user.is_customer,
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }, status=201)

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer