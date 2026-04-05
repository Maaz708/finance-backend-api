from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.

class User(AbstractUser):
    ROLE_CHOICES = (
        ('VIEWER','Viewer'),
        ('ANALYST','Analyst'),
        ('ADMIN','Admin'),
    )

    role = models.CharField(max_length=10, choices = ROLE_CHOICES, default='VIEWER')
    is_active= models.BooleanField(default=True)
