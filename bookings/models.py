import uuid
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.db import models
from park.models import Activity


def generate_code(prefix='SP'):
    """Generate a short unique booking code."""
    return f'{prefix}-{uuid.uuid4().hex[:8].upper()}'


class TicketBooking(models.Model):
    """Park entry ticket booking."""
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ticket_bookings')
    visit_date = models.DateField()
    adults = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    children = models.PositiveIntegerField(default=0)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_status = models.CharField(max_length=20, default='Pending')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    booking_code = models.CharField(max_length=20, unique=True, default=generate_code, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.booking_code} ({self.user.username})'


class ActivityBooking(models.Model):
    """Activity booking for a specific date and time slot."""
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]
    TIME_SLOTS = [
        ('08:00 AM - 10:00 AM', '08:00 AM - 10:00 AM'),
        ('10:00 AM - 12:00 PM', '10:00 AM - 12:00 PM'),
        ('02:00 PM - 04:00 PM', '02:00 PM - 04:00 PM'),
        ('04:00 PM - 06:00 PM', '04:00 PM - 06:00 PM'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activity_bookings')
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name='bookings')
    date = models.DateField()
    time_slot = models.CharField(max_length=40, choices=TIME_SLOTS)
    people = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_status = models.CharField(max_length=20, default='Pending')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    booking_code = models.CharField(max_length=20, unique=True, default=generate_code, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.booking_code} - {self.activity.name}'
