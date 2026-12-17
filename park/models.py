"""Park content models: facilities, attractions, activities, services, events, gallery, notices, trails, FAQ."""
from django.db import models
from django.utils.text import slugify
from core.models import TimeStampedModel
from core.validators import validate_image_file


class Facility(TimeStampedModel):
    """Park facilities such as restrooms, parking, food court, first aid (M03)."""
    CATEGORY_CHOICES = [
        ('restroom', 'Restrooms'),
        ('parking', 'Parking'),
        ('food', 'Food & Refreshments'),
        ('medical', 'First Aid & Medical'),
        ('other', 'Other'),
    ]
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='other')
    description = models.TextField()
    location_note = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Facilities'
        ordering = ['name']
        indexes = [models.Index(fields=['category', 'is_active'])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Attraction(TimeStampedModel):
    """Park attractions: gardens, lakes, viewpoints, etc. (M04)."""
    CATEGORY_CHOICES = [
        ('garden', 'Garden'),
        ('lake', 'Lake & Waterbody'),
        ('viewpoint', 'Viewpoint'),
        ('heritage', 'Heritage & Monument'),
        ('kids', 'Kids Zone'),
    ]
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='garden')
    description = models.TextField()
    image = models.ImageField(
        upload_to='attractions/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']
        indexes = [models.Index(fields=['category', 'is_published'])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Activity(TimeStampedModel):
    """Park activities: boating, cycling, nature walks, etc. (M05)."""
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    timing = models.CharField(max_length=120, default='7:00 AM – 6:00 PM')
    age_limit = models.CharField(max_length=80, default='All ages')
    fee_info = models.CharField(max_length=120, default='Free / Nominal counter fee')
    description = models.TextField()
    image = models.ImageField(
        upload_to='activities/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    is_published = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Activities'
        ordering = ['name']
        indexes = [models.Index(fields=['is_published'])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class VisitorService(TimeStampedModel):
    """Visitor services: guided tours, lost & found, accessibility, rules (M06)."""
    SERVICE_TYPES = [
        ('guided_tour', 'Guided Tours'),
        ('lost_found', 'Lost & Found'),
        ('accessibility', 'Accessibility'),
        ('rules', 'Park Rules & Safety'),
    ]
    title = models.CharField(max_length=150)
    service_type = models.CharField(max_length=30, choices=SERVICE_TYPES, default='guided_tour')
    description = models.TextField()
    contact_info = models.CharField(max_length=150, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['service_type', 'title']

    def __str__(self):
        return self.title


class Event(TimeStampedModel):
    """Upcoming park events (M07)."""
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    event_date = models.DateTimeField()
    venue = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(
        upload_to='events/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['event_date']
        indexes = [models.Index(fields=['event_date', 'is_published'])]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class GalleryAlbum(TimeStampedModel):
    """Photo album for park gallery (M08)."""
    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    description = models.TextField(blank=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class GalleryImage(TimeStampedModel):
    """Individual image inside a GalleryAlbum (M08)."""
    album = models.ForeignKey(GalleryAlbum, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='gallery/', validators=[validate_image_file])
    caption = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.caption or f'Image in {self.album.title}'


class Notice(TimeStampedModel):
    """Park notices and alerts with expiry date (M13)."""
    NOTICE_TYPES = [
        ('info', 'General Info'),
        ('maintenance', 'Maintenance'),
        ('weather', 'Weather Alert'),
        ('closure', 'Partial Closure'),
    ]
    title = models.CharField(max_length=180)
    notice_type = models.CharField(max_length=20, choices=NOTICE_TYPES, default='info')
    message = models.TextField()
    expiry_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [models.Index(fields=['is_active', 'expiry_date'])]

    def __str__(self):
        return self.title


class Trail(TimeStampedModel):
    """Park trails and map info (M14)."""
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('challenging', 'Challenging'),
    ]
    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    length_km = models.DecimalField(max_digits=5, decimal_places=2)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='easy')
    description = models.TextField()
    map_image = models.ImageField(
        upload_to='trails/',
        blank=True,
        null=True,
        validators=[validate_image_file],
    )
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.name} ({self.length_km} km)'


class FAQ(TimeStampedModel):
    """Frequently Asked Questions (M15)."""
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'
        ordering = ['order', 'id']

    def __str__(self):
        return self.question
