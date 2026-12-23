from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ReviewForm
from .models import Activity, Attraction, Event, Facility, GalleryImage, Review


def home(request):
    """Home page: park overview, highlights, active events, park reviews, and contact info."""
    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            rev = form.save(commit=False)
            rev.user = request.user
            rev.save()
            messages.success(request, 'Thank you for reviewing Spero Park!')
            return redirect('park:home')
    else:
        form = ReviewForm()

    facilities = Facility.objects.filter(is_active=True)[:3]
    attractions = Attraction.objects.filter(is_active=True)[:3]
    activities = Activity.objects.filter(is_active=True)[:3]
    events = Event.objects.filter(is_active=True)[:3]
    reviews = Review.objects.filter(activity__isnull=True, attraction__isnull=True, is_visible=True).select_related('user')[:6]
    return render(
        request,
        'park/home.html',
        {
            'facilities': facilities,
            'attractions': attractions,
            'activities': activities,
            'events': events,
            'reviews': reviews,
            'review_form': form,
        },
    )


def facility_list(request):
    facilities = Facility.objects.filter(is_active=True)
    return render(request, 'park/facility_list.html', {'facilities': facilities})


def facility_detail(request, pk):
    facility = get_object_or_404(Facility, pk=pk, is_active=True)
    return render(request, 'park/facility_detail.html', {'facility': facility})


def attraction_list(request):
    q = request.GET.get('q', '').strip()
    attractions = Attraction.objects.filter(is_active=True)
    if q:
        attractions = attractions.filter(name__icontains=q) | attractions.filter(description__icontains=q)
    return render(request, 'park/attraction_list.html', {'attractions': attractions, 'q': q})


def attraction_detail(request, pk):
    attraction = get_object_or_404(Attraction, pk=pk, is_active=True)
    reviews = attraction.reviews.filter(is_visible=True).select_related('user')
    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            rev = form.save(commit=False)
            rev.user = request.user
            rev.attraction = attraction
            rev.save()
            messages.success(request, 'Thank you for your review!')
            return redirect('park:attraction_detail', pk=attraction.pk)
    else:
        form = ReviewForm()
    return render(
        request,
        'park/attraction_detail.html',
        {'attraction': attraction, 'reviews': reviews, 'form': form},
    )


def activity_list(request):
    q = request.GET.get('q', '').strip()
    activities = Activity.objects.filter(is_active=True)
    if q:
        activities = activities.filter(name__icontains=q) | activities.filter(description__icontains=q)
    return render(request, 'park/activity_list.html', {'activities': activities, 'q': q})


def activity_detail(request, pk):
    activity = get_object_or_404(Activity, pk=pk, is_active=True)
    reviews = activity.reviews.filter(is_visible=True).select_related('user')
    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            rev = form.save(commit=False)
            rev.user = request.user
            rev.activity = activity
            rev.save()
            messages.success(request, 'Thank you for your review!')
            return redirect('park:activity_detail', pk=activity.pk)
    else:
        form = ReviewForm()
    return render(
        request,
        'park/activity_detail.html',
        {'activity': activity, 'reviews': reviews, 'form': form},
    )


def services(request):
    """Visitor services/info page: opening hours, rules, directions."""
    return render(request, 'park/services.html')


def event_list(request):
    events = Event.objects.filter(is_active=True)
    return render(request, 'park/event_list.html', {'events': events})


def gallery_list(request):
    photos = GalleryImage.objects.filter(is_active=True)
    return render(request, 'park/gallery_list.html', {'photos': photos})


def faq(request):
    return render(request, 'park/faq.html')
