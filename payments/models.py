from django.db import models
from bills.models import Bill
from income.models import Income


class Payment(models.Model):
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, null=True)
    income = models.ForeignKey(Income, on_delete=models.CASCADE, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    method = models.CharField(max_length=50)