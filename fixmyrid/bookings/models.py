from django.conf import settings
from django.db import models

from customer.models import Vehicle
from mechanic.models import MechanicProfile
from services.models import ProblemCategory


class ServiceRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        ACCEPTED = 'accepted', 'Accepted'
        ON_THE_WAY = 'on_the_way', 'On The Way'
        REPAIRING = 'repairing', 'Repairing'
        COMPLETED = 'completed', 'Completed'
        CANCELLED = 'cancelled', 'Cancelled'

    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='service_requests')
    mechanic = models.ForeignKey(MechanicProfile, on_delete=models.CASCADE, related_name='service_requests')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name='service_requests')
    problem = models.ForeignKey(ProblemCategory, on_delete=models.SET_NULL, null=True, related_name='service_requests')
    description = models.TextField(blank=True, help_text='Additional details about the problem')
    location = models.CharField(max_length=255)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    booking_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    class Meta:
        ordering = ['-booking_date']

    @property
    def status_progress(self):
        """Return percentage progress for a visual status bar."""
        order = ['pending', 'accepted', 'on_the_way', 'repairing', 'completed']
        if self.status == 'cancelled':
            return 0
        try:
            idx = order.index(self.status)
        except ValueError:
            idx = 0
        return int((idx / (len(order) - 1)) * 100)

    def __str__(self):
        return f"Request #{self.id} - {self.customer} -> {self.mechanic}"
