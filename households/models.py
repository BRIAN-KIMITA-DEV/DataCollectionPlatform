from django.db import models
from django.conf import settings
from locations.models import Ward

class Household(models.Model):
    household_number = models.CharField(max_length=30, unique=True)
    household_head_name = models.CharField(max_length=150)
    ward = models.ForeignKey( Ward,on_delete=models.PROTECT, related_name='households')
    village = models.CharField(max_length=150)
    physical_address = models.CharField(max_length=255, blank=True)
    phone_number = models.CharField(max_length=20, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='registered_households')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    class RegistrationSource(models.TextChoices):
        MANUAL = 'MANUAL', 'Manual Entry'
        UPLOAD = 'UPLOAD', 'File Upload'

    registration_source = models.CharField(max_length=10, choices=RegistrationSource.choices, default=RegistrationSource.MANUAL)
    def __str__(self):
        return f"{self.household_number} - {self.household_head_name}"

    class Meta:
        ordering = ['household_number']
        verbose_name = 'Household'
        verbose_name_plural = 'Households'
