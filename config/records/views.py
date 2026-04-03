from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, render
from rest_framework.filters import OrderingFilter
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Record
from .serializers import RecordSerializer
from core.permissions import IsAdmin, IsAnalystOrAdmin
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import BasePermission, IsAuthenticated

# Custom permission: admin only
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'admin'
    
class RecordViewSet(ModelViewSet):
    serializer_class = RecordSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [OrderingFilter]
    ordering_fields = ['amount', 'date', 'created_at']

    def get_queryset(self):
        return Record.objects.filter(user=self.request.user)   # ✅ FIX

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)  # already added earlier ✅

    def get_permissions(self):
        # Only admin can create/update/delete/list/retrieve records
        if self.action in ['create', 'update', 'partial_update', 'destroy', 'list', 'retrieve']:
            return [IsAdmin()]
        return super().get_permissions()

def record_list_page(request):
    return render(request, 'records/record_list.html')

def add_record_page(request):
    return render(request, 'records/add_record.html')

def edit_record_page(request):
    if request.user.role != 'admin':
        return HttpResponseForbidden("You are not authorized")
    return render(request, 'records/edit_record.html')