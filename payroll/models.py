from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Employee(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="employees", null=True, blank=True)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    date_hired = models.DateField(auto_now_add=True)
    birth_date = models.DateField(null=True, blank=True)
    position = models.CharField(max_length=200, null=True, blank=True)
    role = models.CharField(max_length=200, null=True, blank=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    allowances = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Payroll(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("processed", "Processed"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    month = models.DateField()  # You can store the month as the first day of month
    total_salary = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    processed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.name} - {self.month.strftime('%B %Y')}"
