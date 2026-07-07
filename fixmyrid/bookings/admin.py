from django.contrib import admin
from .models import ServiceRequest


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'mechanic', 'problem', 'status', 'booking_date')
    list_filter = ('status', 'problem')
    search_fields = ('customer__username', 'mechanic__shop_name', 'location')
