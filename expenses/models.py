from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ("office", "Office Supplies"),
        ("marketing", "Marketing"),
        ("meals", "Meals"),
        ("software", "Software"),
        ("travel", "Travel"),
        ("utilities", "Utilities"),
        ("salary", "Salary"),
        ("rent", "Rent"),
        ("insurance", "Insurance"),
        ("taxes", "Taxes"),
        ("donations", "Donations"),
        ("misc", "Miscellaneous"),
        ("other", "Other"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField(null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)
    receipt = models.FileField(upload_to="receipts/", null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.amount}"
