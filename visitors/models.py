"""Visitor interaction models: Enquiry, Feedback, VisitBooking."""
import uuid
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from core.models import TimeStampedModel
from park.models import Activity


def generate_booking_code():
    """Generate a unique 10-character booking code prefixed with SP-."""
    return f'SP-{uuid.uuid4().hex[:8].upper()}'


class Enquiry(TimeStampedModel):
    """Visitor enquiries with staff/admin reply and status tracking (M09)."""
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('closed', 'Closed'),
    ]
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    admin_reply = models.TextField(blank=True)
    replied_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='replied_enquiries',
    )
    replied_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name_plural = 'Enquiries'
        ordering = ['-created_at']
        indexes = [models.Index(fields=['status', '-created_at'])]

    def __str__(self):
        return f'{self.subject} ({self.get_status_display()})'


class Feedback(TimeStampedModel):
    """Visitor feedback and star ratings (M10)."""
    visitor_name = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField()
    is_published = models.BooleanField(default=True)

    class Meta:
        verbose_name_plural = 'Feedback'
        ordering = ['-created_at']
        indexes = [models.Index(fields=['is_published', '-created_at'])]

    def __str__(self):
        return f'{self.visitor_name} - {self.rating}/5'


class VisitBooking(TimeStampedModel):
    """Visit registration with unique booking code and gate check-in (M11, M12)."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='visit_bookings',
    )
    booking_code = models.CharField(
        max_length=20,
        unique=True,
        default=generate_booking_code,
        editable=False,
    )
    visitor_name = models.CharField(max_length=120)
    visitor_email = models.EmailField()
    visitor_phone = models.CharField(max_length=30, blank=True)
    visit_date = models.DateField()
    group_size = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
    )
    activity_interest = models.ForeignKey(
        Activity,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bookings',
    )
    notes = models.TextField(blank=True)
    checked_in = models.BooleanField(default=False)
    checked_in_at = models.DateTimeField(null=True, blank=True)
    checked_in_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='checked_in_bookings',
    )

    class Meta:
        ordering = ['-visit_date', '-created_at']
        indexes = [
            models.Index(fields=['booking_code']),
            models.Index(fields=['visit_date', 'checked_in']),
        ]

    def __str__(self):
        return f'{self.booking_code} - {self.visitor_name} ({self.visit_date})'
