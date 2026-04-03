from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from records.models import Record
from django.db.models import Sum

class DashboardSummary(APIView):

    def get(self, request):
        income = Record.objects.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
        expense = Record.objects.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0

        return Response({
            "total_income": income,
            "total_expense": expense,
            "balance": income - expense
        })

from django.shortcuts import render
from records.models import Record
from django.db.models import Sum

def admin_dashboard(request):
    user = request.user

    if user.role == 'admin':
        records = Record.objects.all()
    else:
        records = Record.objects.filter(user=user)

    income = records.filter(type='income').aggregate(total=Sum('amount'))['total'] or 0
    expense = records.filter(type='expense').aggregate(total=Sum('amount'))['total'] or 0
    balance = income - expense

    return render(request, 'admin_dashboard.html', {
        'income': income,
        'expense': expense,
        'balance': balance
    })

def analyst_dashboard(request):
    records = Record.objects.all()

    # ✅ Calculate totals
    income_total = records.filter(type='income').aggregate(total=Sum('amount'))['total'] or 0
    expense_total = records.filter(type='expense').aggregate(total=Sum('amount'))['total'] or 0

    return render(request, 'analyst_dashboard.html', {
        'records': records,
        'income_total': income_total,
        'expense_total': expense_total
    })


def viewer_dashboard(request):
    # Use lowercase 'income' and 'expense' because your Record.type uses 'income'/'expense'
    income = Record.objects.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    expense = Record.objects.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0

    balance = income - expense

    return render(request, 'viewer_dashboard.html', {
        'income': income,
        'expense': expense,
        'balance': balance
    })