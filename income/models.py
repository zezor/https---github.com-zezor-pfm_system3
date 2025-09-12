from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Income(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("received", "Received"),
        ("invoiced", "Invoiced"),
    ]
    
    INCOME_SOURCE = [
        ("sales", "Sales"),
        ("services", "Services"),
        ("interest", "Interest"),
        ("dividends", "Dividends"),
        ("rent", "Rent"),
        ("royalties", "Royalties"),
        ("other", "Other"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    source = models.CharField(max_length=200, choices=INCOME_SOURCE, default="services")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.source} - {self.amount}"
