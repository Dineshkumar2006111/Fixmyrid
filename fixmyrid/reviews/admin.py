from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('mechanic', 'customer', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('mechanic__shop_name', 'customer__username')
