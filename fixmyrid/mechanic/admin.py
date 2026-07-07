from django.contrib import admin
from .models import MechanicProfile


@admin.register(MechanicProfile)
class MechanicProfileAdmin(admin.ModelAdmin):
    list_display = ('shop_name', 'user', 'specialization', 'experience', 'status', 'verified')
    list_filter = ('verified', 'status', 'specialization')
    search_fields = ('shop_name', 'user__username', 'user__email')
    actions = ['verify_mechanics']

    def verify_mechanics(self, request, queryset):
        queryset.update(verified=True)
    verify_mechanics.short_description = "Mark selected mechanics as verified"
