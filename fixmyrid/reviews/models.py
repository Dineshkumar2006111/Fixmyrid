from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

from mechanic.models import MechanicProfile
from bookings.models import ServiceRequest


class Review(models.Model):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reviews_given')
    mechanic = models.ForeignKey(MechanicProfile, on_delete=models.CASCADE, related_name='reviews')
    service_request = models.OneToOneField(ServiceRequest, on_delete=models.CASCADE, related_name='review', null=True, blank=True)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.rating}★ by {self.customer} for {self.mechanic}"
