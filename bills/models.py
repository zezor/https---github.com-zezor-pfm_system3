from django.db import models
from django.conf import settings
User = settings.AUTH_USER_MODEL


class Vendor(models.Model):
    name = models.CharField(max_length=255)
    contact_info = models.TextField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    item_supplied = models.CharField(max_length=100, blank=True, null=True)


    def __str__(self):
        return self.name
    

class Bill(models.Model):
    STATUS_CHOICES = [
        ("upcoming", "Upcoming"),
        ("paid", "Paid"),
        ("overdue", "Overdue"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="upcoming")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vendor} - {self.amount}"
    

