from django.db import models


class ProblemCategory(models.Model):
    """Problem categories customers can select when booking, e.g. Flat Tyre, Battery Problem."""
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=50, default='bi-tools', help_text='Bootstrap icon class name')
    description = models.CharField(max_length=255, blank=True)

    class Meta:
        verbose_name_plural = 'Problem Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Service(models.Model):
    """General services offered on the platform (shown on the public Services page)."""
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='bi-wrench')
    base_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title
