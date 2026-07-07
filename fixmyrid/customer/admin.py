from django.contrib import admin
from .models import Vehicle


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('customer', 'vehicle_type', 'brand', 'model', 'registration_number')
    list_filter = ('vehicle_type',)
    search_fields = ('brand', 'model', 'registration_number', 'customer__username')
