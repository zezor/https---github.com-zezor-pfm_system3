from django.db import models
from bills.models import Bill
from income.models import Income

class Customer(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.name



class Invoice(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    invoice_number = models.CharField(max_length=100, unique=True)
    issue_date = models.DateField()
    due_date = models.DateField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    pdf = models.FileField(upload_to='invoices/', blank=True, null=True)

    def __str__(self):
        return self.invoice_number



class InvoiceCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    





class Payment(models.Model):
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, null=True)
    income = models.ForeignKey(Income, on_delete=models.CASCADE, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    method = models.ForeignKey('BillPaymentMethod', on_delete=models.CASCADE, null=True, blank=True)


class BillPaymentMethod(models.Model):
    method_name = models.CharField(max_length=100)
    details = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.method_name