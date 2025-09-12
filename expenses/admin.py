from django.contrib import admin
from .models import Expense

# Register your models here.
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('id', 'amount', 'date', 'category', 'description')
    search_fields = ('category',)

admin.site.register(Expense, ExpenseAdmin)
