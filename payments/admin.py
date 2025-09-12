from django.contrib import admin
from .models import Payment

# Register your models here.
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'bill', 'income', 'amount', 'date', 'method')
    search_fields = ('method',)

admin.site.register(Payment, PaymentAdmin)
