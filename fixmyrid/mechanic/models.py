from django.conf import settings
from django.db import models


class MechanicProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='mechanic_profile')
    shop_name = models.CharField(max_length=150)
    specialization = models.CharField(max_length=150, help_text='e.g. Bike Repair, Car AC, Engine Work')
    experience = models.PositiveIntegerField(default=0, help_text='Years of experience')
    address = models.CharField(max_length=255)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    document = models.FileField(upload_to='documents/', blank=True, null=True)
    profile_photo = models.ImageField(upload_to='profiles/', blank=True, null=True)

    class Status(models.TextChoices):
        ONLINE = 'online', 'Online'
        OFFLINE = 'offline', 'Offline'
        BUSY = 'busy', 'Busy'

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.OFFLINE)
    verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def average_rating(self):
        from reviews.models import Review
        agg = Review.objects.filter(mechanic=self).aggregate(avg=models.Avg('rating'))
        return round(agg['avg'], 1) if agg['avg'] else 0

    @property
    def review_count(self):
        return self.reviews.count()

    @property
    def completed_jobs_count(self):
        return self.service_requests.filter(status='completed').count()

    def __str__(self):
        return f"{self.shop_name} - {self.user.get_full_name() or self.user.username}"
