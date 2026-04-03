from rest_framework import generics
from .models import User
from .serializers import RegisterSerializer, UserListSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from core.permissions import IsAdmin
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import APIView, api_view   
from rest_framework import generics, permissions 
from rest_framework import status,viewsets
from rest_framework.permissions import AllowAny                                                                                                                                                                                                                                                      

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.AllowAny()]
        return super().get_permissions()

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return getattr(request.user, "role", "").lower() == "admin"


  
class UserListView(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserListSerializer   # ✅ use new serializer
    permission_classes = [IsAuthenticated, IsAdmin]
    lookup_field = 'id' 

    def update(self, request, *args, **kwargs):
        user = self.get_object()
        role = request.data.get("role")
        if role and role.lower() in ["admin", "analyst", "viewer"]:
            user.role = role.lower()
            user.save()
            serializer = self.get_serializer(user)
            return Response(serializer.data)
        return Response({"detail": "Invalid role"}, status=status.HTTP_400_BAD_REQUEST)



class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Invalid email"}, status=401)

        if not user.check_password(password):
            return Response({"error": "Invalid password"}, status=401)

        # ✅ Generate JWT
        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "role": user.role,
            "email": user.email
        })
        
@api_view(['POST'])
def logout_view(request):
    try:
        refresh_token = request.data.get("refresh")
        token = RefreshToken(refresh_token)
        token.blacklist()

        return Response({"message": "Logged out successfully"})
    except Exception:
        return Response({"error": "Invalid token"}, status=400)
    
def user_list_page(request):
    return render(request, 'users/user_list.html')

def add_user_page(request):
    return render(request, 'users/add_user.html')

def login_page(request):
    return render(request, 'login.html')

