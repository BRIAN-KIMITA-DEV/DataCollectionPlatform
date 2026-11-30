from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
#AbstractUser: inherits Django's existing user authentication fields and functionality.
class User(AbstractUser):
#Role: defines our four approved roles.
    class Roles(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrator'
        MANAGER = 'MANAGER', 'Survey Manager'
        SUPERVISOR = 'SUPERVISOR', 'Field Supervisor'
        ENUMERATOR = 'ENUMERATOR', 'Enumerator'
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.ENUMERATOR)