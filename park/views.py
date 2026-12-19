from django.shortcuts import get_object_or_404, render
from .models import Activity, Attraction, Facility


def home(request):
    """Home page: park overview, highlights, and contact info."""
    facilities = Facility.objects.filter(is_active=True)[:3]
    attractions = Attraction.objects.filter(is_active=True)[:3]
    activities = Activity.objects.filter(is_active=True)[:3]
    return render(
        request,
        'park/home.html',
        {
            'facilities': facilities,
            'attractions': attractions,
            'activities': activities,
        },
    )


def facility_list(request):
    facilities = Facility.objects.filter(is_active=True)
    return render(request, 'park/facility_list.html', {'facilities': facilities})


def facility_detail(request, pk):
    facility = get_object_or_404(Facility, pk=pk, is_active=True)
    return render(request, 'park/facility_detail.html', {'facility': facility})


def attraction_list(request):
    attractions = Attraction.objects.filter(is_active=True)
    return render(request, 'park/attraction_list.html', {'attractions': attractions})


def attraction_detail(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk, is_active=True)
    return render(request, 'park/attraction_detail.html', {'attraction': attraction})


def activity_list(request):
    activities = Activity.objects.filter(is_active=True)
    return render(request, 'park/activity_list.html', {'activities': activities})


def activity_detail(request, pk):
    activity = get_object_or_404(Activity, pk=pk, is_active=True)
    return render(request, 'park/activity_detail.html', {'activity': activity})


def services(request):
    """Visitor services/info page: opening hours, rules, directions."""
    return render(request, 'park/services.html')
