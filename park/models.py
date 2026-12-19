from django.db import models


class ParkInfo(models.Model):
    """Stores general park information shown on Home, Services, and Footer."""
    name = models.CharField(max_length=150, default='Spero Park')
    description = models.TextField(
        default='Spero Park is a peaceful green space for families, nature lovers, and visitors.'
    )
    address = models.TextField(default='Spero Park Avenue, Green Valley')
    phone = models.CharField(max_length=40, default='+91 98765 43210')
    email = models.EmailField(default='info@speropark.example.com')
    opening_hours = models.CharField(max_length=150, default='6:00 AM - 8:00 PM (Daily)')

    class Meta:
        verbose_name = 'Park Information'
        verbose_name_plural = 'Park Information'

    def __str__(self):
        return self.name

    @classmethod
    def get_solo(cls):
        """Return the single ParkInfo record, creating it if missing."""
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Facility(models.Model):
    """Park facilities like restrooms, parking, food court, first aid."""
    name = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to='facilities/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Facilities'
        ordering = ['name']

    def __str__(self):
        return self.name


class Attraction(models.Model):
    """Park attractions like gardens, lakes, and viewpoints."""
    name = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to='attractions/', blank=True, null=True)
    location_note = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Activity(models.Model):
    """Park activities like boating, cycling, and nature walks."""
    name = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to='activities/', blank=True, null=True)
    timing = models.CharField(max_length=120, default='7:00 AM - 6:00 PM')
    price = models.CharField(max_length=80, default='Free')
    age_limit = models.CharField(max_length=80, default='All ages')
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Activities'
        ordering = ['name']

    def __str__(self):
        return self.name
