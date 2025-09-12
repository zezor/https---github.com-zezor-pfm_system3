from django.contrib import admin
from .models import Payroll, Employee

# Register your models here.
class PayrollAdmin(admin.ModelAdmin):
    list_display = ('id', 'month', 'processed_at')
    search_fields = ('month',)

admin.site.register(Payroll, PayrollAdmin)

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'position', 'date_hired')
    search_fields = ('first_name', 'last_name', 'position',)

admin.site.register(Employee, EmployeeAdmin)

