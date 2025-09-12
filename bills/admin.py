from django.contrib import admin
from .models import Bill

# Register your models here.
class BillAdmin(admin.ModelAdmin):
    list_display = ('id', 'amount', 'due_date', 'status')
    search_fields = ('status',)

admin.site.register(Bill, BillAdmin)
