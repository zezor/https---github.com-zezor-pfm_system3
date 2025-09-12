from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from expenses.models import Expense
from income.models import Income
from bills.models import Bill
from payroll.models import Payroll
from django.db.models import Sum
from datetime import date

class ReportsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        today = date.today()
        current_month = today.month
        current_year = today.year

        # Income
        total_income = Income.objects.filter(user=user).aggregate(Sum("amount"))["amount__sum"] or 0
        monthly_income = Income.objects.filter(
            user=user, due_date__month=current_month, due_date__year=current_year
        ).aggregate(Sum("amount"))["amount__sum"] or 0

        # Expenses
        total_expenses = Expense.objects.filter(user=user).aggregate(Sum("amount"))["amount__sum"] or 0
        monthly_expenses = Expense.objects.filter(
            user=user, date__month=current_month, date__year=current_year
        ).aggregate(Sum("amount"))["amount__sum"] or 0

        # Bills
        upcoming_bills = Bill.objects.filter(user=user, status="upcoming").count()
        overdue_bills = Bill.objects.filter(user=user, status="overdue").count()

        # Payroll
        monthly_payroll = Payroll.objects.filter(
            employee__user=user, month__month=current_month, month__year=current_year
        ).aggregate(Sum("total_salary"))["total_salary__sum"] or 0

        data = {
            "totals": {
                "income": total_income,
                "expenses": total_expenses,
            },
            "monthly": {
                "income": monthly_income,
                "expenses": monthly_expenses,
                "payroll": monthly_payroll,
            },
            "bills": {
                "upcoming": upcoming_bills,
                "overdue": overdue_bills,
            },
        }

        return Response(data)
