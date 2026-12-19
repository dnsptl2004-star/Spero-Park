from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Stores extra contact details for a user."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f'{self.user.username} Profile'
