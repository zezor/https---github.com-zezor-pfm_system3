from django.contrib import admin
from .models import Income

class IncomeAdmin(admin.ModelAdmin):
    list_display = ('id', 'amount', 'due_date', 'source', 'status', 'created_at')
    search_fields = ('source',)

admin.site.register(Income, IncomeAdmin)
