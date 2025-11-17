from django.db import models
from django.contrib.auth.models import AbstractUser

class UserProfile(AbstractUser):
    USER_TYPES = (
        ("admin", "Admin"),
        ("customer", "Customer")
    )
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode =models.CharField(max_length=10)
    user_type = models.CharField(choices=USER_TYPES, max_length=10, default="customer")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)