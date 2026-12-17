"""Public views for park content: M03-M08, M13-M15."""
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from .models import (
    Activity,
    Attraction,
    Event,
    FAQ,
    Facility,
    GalleryAlbum,
    Notice,
    Trail,
    VisitorService,
)


def _paginate(request, queryset, per_page=9):
    paginator = Paginator(queryset, per_page)
    return paginator.get_page(request.GET.get('page'))


def facility_list(request):
    qs = Facility.objects.filter(is_active=True)
    category = request.GET.get('category', '').strip()
    q = request.GET.get('q', '').strip()
    if category:
        qs = qs.filter(category=category)
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
    return render(
        request,
        'park/facility_list.html',
        {
            'page_obj': _paginate(request, qs),
            'categories': Facility.CATEGORY_CHOICES,
            'selected_category': category,
            'q': q,
        },
    )


def attraction_list(request):
    qs = Attraction.objects.filter(is_published=True)
    category = request.GET.get('category', '').strip()
    q = request.GET.get('q', '').strip()
    if category:
        qs = qs.filter(category=category)
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
    return render(
        request,
        'park/attraction_list.html',
        {
            'page_obj': _paginate(request, qs),
            'categories': Attraction.CATEGORY_CHOICES,
            'selected_category': category,
            'q': q,
        },
    )


def attraction_detail(request, slug):
    attraction = get_object_or_404(Attraction, slug=slug, is_published=True)
    return render(request, 'park/attraction_detail.html', {'attraction': attraction})


def activity_list(request):
    qs = Activity.objects.filter(is_published=True)
    q = request.GET.get('q', '').strip()
    if q:
        qs = qs.filter(Q(name__icontains=q) | Q(description__icontains=q))
    return render(request, 'park/activity_list.html', {'page_obj': _paginate(request, qs), 'q': q})


def activity_detail(request, slug):
    activity = get_object_or_404(Activity, slug=slug, is_published=True)
    return render(request, 'park/activity_detail.html', {'activity': activity})


def service_list(request):
    services = VisitorService.objects.filter(is_active=True)
    return render(request, 'park/service_list.html', {'services': services})


def event_list(request):
    qs = Event.objects.filter(is_published=True)
    q = request.GET.get('q', '').strip()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(venue__icontains=q) | Q(description__icontains=q))
    return render(request, 'park/event_list.html', {'page_obj': _paginate(request, qs), 'q': q})


def event_detail(request, slug):
    event = get_object_or_404(Event, slug=slug, is_published=True)
    return render(request, 'park/event_detail.html', {'event': event})


def gallery_list(request):
    albums = GalleryAlbum.objects.filter(is_published=True).prefetch_related('images')
    return render(request, 'park/gallery_list.html', {'albums': albums})


def notice_list(request):
    today = timezone.localdate()
    notices = Notice.objects.filter(is_active=True).filter(
        Q(expiry_date__isnull=True) | Q(expiry_date__gte=today)
    )
    return render(request, 'park/notice_list.html', {'notices': notices})


def trail_list(request):
    trails = Trail.objects.filter(is_published=True)
    difficulty = request.GET.get('difficulty', '').strip()
    if difficulty:
        trails = trails.filter(difficulty=difficulty)
    return render(
        request,
        'park/trail_list.html',
        {
            'trails': trails,
            'difficulties': Trail.DIFFICULTY_CHOICES,
            'selected_difficulty': difficulty,
        },
    )


def faq_list(request):
    faqs = FAQ.objects.filter(is_published=True)
    return render(request, 'park/faq_list.html', {'faqs': faqs})
