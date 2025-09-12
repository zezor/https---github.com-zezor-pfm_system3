from django.contrib import admin
from .models import Payment, BillPaymentMethod, Customer, Invoice, InvoiceCategory

# Register your models here.
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'bill', 'income', 'amount', 'date', 'method')
    search_fields = ('method',)

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone')
    search_fields = ('name', 'email')

class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'invoice_number', 'customer', 'issue_date', 'due_date', 'total_amount')
    search_fields = ('invoice_number', 'customer__name')

class InvoiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


admin.site.register(Payment, PaymentAdmin)
admin.site.register(Customer, CustomerAdmin)
admin.site.register(Invoice, InvoiceAdmin)
admin.site.register(InvoiceCategory, InvoiceCategoryAdmin)
