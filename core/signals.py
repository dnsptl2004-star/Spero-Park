"""Signals to record create, update, and delete actions in AuditLog."""
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver
from core.models import AuditLog, SiteSetting
from park.models import Activity, Attraction, Event, FAQ, Facility, Notice, Trail, VisitorService
from visitors.models import Enquiry, VisitBooking

TRACKED_MODELS = (
    SiteSetting,
    Facility,
    Attraction,
    Activity,
    VisitorService,
    Event,
    Notice,
    Trail,
    FAQ,
    Enquiry,
    VisitBooking,
)


@receiver(post_save)
def log_model_save(sender, instance, created, **kwargs):
    """Log creation or update of tracked models."""
    if sender not in TRACKED_MODELS:
        return
    AuditLog.objects.create(
        action='CREATE' if created else 'UPDATE',
        model_name=sender.__name__,
        object_id=str(instance.pk or ''),
        object_repr=str(instance)[:255],
    )


@receiver(post_delete)
def log_model_delete(sender, instance, **kwargs):
    """Log deletion of tracked models."""
    if sender not in TRACKED_MODELS:
        return
    AuditLog.objects.create(
        action='DELETE',
        model_name=sender.__name__,
        object_id=str(instance.pk or ''),
        object_repr=str(instance)[:255],
    )
