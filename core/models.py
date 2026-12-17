"""Core models: TimeStampedModel, SiteSetting, and AuditLog."""
from django.conf import settings
from django.db import models


class TimeStampedModel(models.Model):
    """Abstract base model adding created_at and updated_at timestamps."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SiteSetting(TimeStampedModel):
    """Singleton-style park configuration and general information (M02, M20)."""
    park_name = models.CharField(max_length=150, default='Spero Park')
    tagline = models.CharField(
        max_length=255,
        default='Where Nature Meets Community — Explore, Relax, Connect',
    )
    about_text = models.TextField(
        default='Spero Park is a community-centered urban nature park offering gardens, trails, and family activities.'
    )
    history = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    timings = models.CharField(max_length=150, default='6:00 AM – 8:00 PM (Daily)')
    address = models.TextField(default='Spero Park Avenue, Green Valley')
    phone = models.CharField(max_length=40, default='+91 98765 43210')
    email = models.EmailField(default='info@speropark.example.com')
    how_to_reach = models.TextField(
        blank=True,
        default='Accessible via City Bus Route 12 and Green Valley Metro Station (10 min walk).',
    )

    class Meta:
        verbose_name = 'Site Setting'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.park_name

    @classmethod
    def get_solo(cls):
        """Return the primary SiteSetting instance, creating one if needed."""
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class AuditLog(models.Model):
    """Records create, update, and delete actions on tracked models (M20)."""
    ACTION_CHOICES = [
        ('CREATE', 'Create'),
        ('UPDATE', 'Update'),
        ('DELETE', 'Delete'),
    ]
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs',
    )
    action = models.CharField(max_length=10, choices=ACTION_CHOICES)
    model_name = models.CharField(max_length=100)
    object_id = models.CharField(max_length=64, blank=True)
    object_repr = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['model_name', 'action']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f'{self.action} {self.model_name}: {self.object_repr}'
