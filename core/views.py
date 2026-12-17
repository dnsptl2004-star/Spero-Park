"""Public views for Home (M01) and About (M02)."""
from django.shortcuts import render
from django.utils import timezone
from django.db.models import Q
from park.models import Activity, Attraction, Event, Notice


def home(request):
    """Landing page with hero, highlights, upcoming events, and active notices."""
    today = timezone.localdate()
    notices = Notice.objects.filter(is_active=True).filter(
        Q(expiry_date__isnull=True) | Q(expiry_date__gte=today)
    )[:3]
    attractions = Attraction.objects.filter(is_published=True)[:3]
    activities = Activity.objects.filter(is_published=True)[:3]
    events = Event.objects.filter(is_published=True, event_date__gte=timezone.now())[:3]
    return render(
        request,
        'core/home.html',
        {
            'notices': notices,
            'attractions': attractions,
            'activities': activities,
            'events': events,
        },
    )


def about(request):
    """About the park page (M02)."""
    return render(request, 'core/about.html')
