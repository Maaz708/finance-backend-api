from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from .models import FinancialRecords
from rest_framework import viewsets
from .serializers import RecordSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Sum
from users.permissions import IsAnalystOrAdmin, IsAdmin
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.exceptions import PermissionDenied

# Create your views here.

class RecordViewSet(viewsets.ModelViewSet):
    serializer_class = RecordSerializer

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    filterset_fields = ['type', 'category', 'date']
    search_fields = ['category', 'notes']
    ordering_fields = ['date', 'amount']

    def get_queryset(self):
        return FinancialRecords.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        if self.request.user.role != "ADMIN":
            raise PermissionDenied("You do not have permission to create records")
        serializer.save(user=self.request.user)
    def perform_update(self,serializer):
        if self.request.user.role != "ADMIN":
            raise PermissionDenied("You do not have permission to update records")
        serializer.save()

    def perform_destroy(self, instance):
        if self.request.user.role != "ADMIN":
            raise PermissionDenied("You do not have permission do delete recprds")
        instance.save()
    def get_permissions(self):
        if self.request.method in ['POST', 'PUT','PATCH',  'DELETE']:
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated(), IsAnalystOrAdmin()]

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAnalystOrAdmin])
def dashboard_summary(request):
    records = FinancialRecords.objects.filter(user = request.user)
    income = records.filter(type='INCOME').aggregate(Sum('amount'))['amount__sum'] or 0
    expense = records.filter(type='EXPENSE').aggregate(Sum('amount'))['amount__sum'] or 0
    return Response({
        "total_income": income,
        "total_expense": expense,
        "net_balance": income-expense
    })
