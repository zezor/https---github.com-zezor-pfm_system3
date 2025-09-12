from django.db import models
from django.conf import settings
User = settings.AUTH_USER_MODEL

class Bill(models.Model):
    STATUS_CHOICES = [
        ("upcoming", "Upcoming"),
        ("paid", "Paid"),
        ("overdue", "Overdue"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    vendor = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="upcoming")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vendor} - {self.amount}"
