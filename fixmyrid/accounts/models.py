from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user model supporting Customer, Mechanic and Admin roles."""

    class Role(models.TextChoices):
        CUSTOMER = 'customer', 'Customer'
        MECHANIC = 'mechanic', 'Mechanic'
        ADMIN = 'admin', 'Admin'

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER)
    phone = models.CharField(max_length=15, blank=True)
    address = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_customer(self):
        return self.role == self.Role.CUSTOMER

    def is_mechanic(self):
        return self.role == self.Role.MECHANIC

    def is_admin_role(self):
        return self.role == self.Role.ADMIN or self.is_superuser

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
