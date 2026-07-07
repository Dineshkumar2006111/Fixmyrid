from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'mechanic', 'reason', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('reason', 'customer__username', 'mechanic__shop_name')
