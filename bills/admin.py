from django.contrib import admin
from .models import Bill, Vendor

# Register your models here.
class BillAdmin(admin.ModelAdmin):
    list_display = ('id', 'amount', 'due_date', 'status')
    search_fields = ('status',)

admin.site.register(Bill, BillAdmin)


class VendorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'contact_info', 'address', 'item_supplied')
    search_fields = ('name',)

admin.site.register(Vendor, VendorAdmin)
