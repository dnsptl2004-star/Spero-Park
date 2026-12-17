"""Views for Staff and Admin Portal (M09, M12, M16, M18, M20)."""
import csv
import json
from datetime import timedelta
from django.contrib import messages
from django.db.models import Count, Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from core.models import AuditLog, SiteSetting
from park.models import Activity, Attraction, Event, FAQ, Facility, Notice
from visitors.models import Enquiry, VisitBooking
from .decorators import admin_required, is_admin_user, staff_required
from .forms import (
    ActivityForm,
    AttractionForm,
    EnquiryReplyForm,
    EventForm,
    FAQForm,
    FacilityForm,
    NoticeForm,
    SiteSettingForm,
)


@staff_required
def portal_home(request):
    """Dashboard with stat cards and Chart.js datasets (M16)."""
    today = timezone.localdate()
    today_visitors = (
        VisitBooking.objects.filter(visit_date=today, checked_in=True).aggregate(total=Sum('group_size'))['total'] or 0
    )
    total_bookings = VisitBooking.objects.count()
    open_enquiries = Enquiry.objects.exclude(status='closed').count()
    active_notices = Notice.objects.filter(is_active=True).count()

    # Visitors per day (last 7 days)
    day_labels = []
    day_counts = []
    for offset in range(6, -1, -1):
        d = today - timedelta(days=offset)
        day_labels.append(d.strftime('%b %d'))
        cnt = VisitBooking.objects.filter(visit_date=d).aggregate(total=Sum('group_size'))['total'] or 0
        day_counts.append(cnt)

    # Enquiries by status
    enq_status = Enquiry.objects.values('status').annotate(count=Count('id'))
    enq_labels = [e['status'].replace('_', ' ').title() for e in enq_status]
    enq_counts = [e['count'] for e in enq_status]

    # Popular activities
    act_stats = (
        VisitBooking.objects.filter(activity_interest__isnull=False)
        .values('activity_interest__name')
        .annotate(count=Count('id'))
        .order_by('-count')[:5]
    )
    act_labels = [a['activity_interest__name'] for a in act_stats]
    act_counts = [a['count'] for a in act_stats]

    return render(
        request,
        'dashboard/home.html',
        {
            'today_visitors': today_visitors,
            'total_bookings': total_bookings,
            'open_enquiries': open_enquiries,
            'active_notices': active_notices,
            'is_admin': is_admin_user(request.user),
            'day_labels_json': json.dumps(day_labels),
            'day_counts_json': json.dumps(day_counts),
            'enq_labels_json': json.dumps(enq_labels),
            'enq_counts_json': json.dumps(enq_counts),
            'act_labels_json': json.dumps(act_labels),
            'act_counts_json': json.dumps(act_counts),
        },
    )


@staff_required
def enquiry_inbox(request):
    status = request.GET.get('status', '').strip()
    enquiries = Enquiry.objects.all()
    if status:
        enquiries = enquiries.filter(status=status)
    return render(request, 'dashboard/enquiry_inbox.html', {'enquiries': enquiries, 'selected_status': status})


@staff_required
def enquiry_reply(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST':
        form = EnquiryReplyForm(request.POST, instance=enquiry)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.replied_by = request.user
            obj.replied_at = timezone.now()
            obj.save()
            messages.success(request, 'Enquiry updated.')
            return redirect('dashboard:enquiry_inbox')
    else:
        form = EnquiryReplyForm(instance=enquiry)
    return render(request, 'dashboard/enquiry_reply.html', {'enquiry': enquiry, 'form': form})


@staff_required
def booking_list(request):
    today = timezone.localdate()
    q = request.GET.get('q', '').strip()
    bookings = VisitBooking.objects.select_related('activity_interest').all()
    if q:
        bookings = bookings.filter(booking_code__icontains=q) | bookings.filter(visitor_name__icontains=q)
    today_checked_in = (
        VisitBooking.objects.filter(visit_date=today, checked_in=True).aggregate(total=Sum('group_size'))['total'] or 0
    )
    return render(
        request,
        'dashboard/booking_list.html',
        {'bookings': bookings[:100], 'q': q, 'today_checked_in': today_checked_in},
    )


@staff_required
def booking_checkin(request, pk):
    booking = get_object_or_404(VisitBooking, pk=pk)
    if request.method == 'POST' and not booking.checked_in:
        booking.checked_in = True
        booking.checked_in_at = timezone.now()
        booking.checked_in_by = request.user
        booking.save()
        messages.success(request, f'{booking.booking_code} checked in ({booking.group_size} visitors).')
    return redirect('dashboard:booking_list')


# --- Admin-only Content CRUD ---
CRUD_CONFIG = {
    'facility': (Facility, FacilityForm, 'Facilities'),
    'attraction': (Attraction, AttractionForm, 'Attractions'),
    'activity': (Activity, ActivityForm, 'Activities'),
    'event': (Event, EventForm, 'Events'),
    'notice': (Notice, NoticeForm, 'Notices'),
    'faq': (FAQ, FAQForm, 'FAQs'),
}


@admin_required
def content_list(request, model_key):
    model_cls, _, title = CRUD_CONFIG[model_key]
    items = model_cls.objects.all()
    return render(request, 'dashboard/content_list.html', {'items': items, 'model_key': model_key, 'title': title})


@admin_required
def content_form(request, model_key, pk=None):
    model_cls, form_cls, title = CRUD_CONFIG[model_key]
    instance = get_object_or_404(model_cls, pk=pk) if pk else None
    if request.method == 'POST':
        form = form_cls(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, f'{title} item saved.')
            return redirect('dashboard:content_list', model_key=model_key)
    else:
        form = form_cls(instance=instance)
    return render(
        request,
        'dashboard/content_form.html',
        {'form': form, 'model_key': model_key, 'title': title, 'instance': instance},
    )


@admin_required
def content_delete(request, model_key, pk):
    model_cls, _, title = CRUD_CONFIG[model_key]
    instance = get_object_or_404(model_cls, pk=pk)
    if request.method == 'POST':
        instance.delete()
        messages.success(request, f'{title} item deleted.')
        return redirect('dashboard:content_list', model_key=model_key)
    return render(
        request,
        'dashboard/content_confirm_delete.html',
        {'instance': instance, 'model_key': model_key, 'title': title},
    )


@admin_required
def reports(request):
    start_date = request.GET.get('start_date', '')
    end_date = request.GET.get('end_date', '')
    bookings = VisitBooking.objects.all()
    if start_date:
        bookings = bookings.filter(visit_date__gte=start_date)
    if end_date:
        bookings = bookings.filter(visit_date__lte=end_date)

    visitors_per_day = bookings.values('visit_date').annotate(
        bookings=Count('id'), visitors=Sum('group_size')
    ).order_by('-visit_date')
    enquiries_by_status = Enquiry.objects.values('status').annotate(count=Count('id'))
    activity_popularity = (
        bookings.filter(activity_interest__isnull=False)
        .values('activity_interest__name')
        .annotate(count=Count('id'))
        .order_by('-count')
    )
    return render(
        request,
        'dashboard/reports.html',
        {
            'start_date': start_date,
            'end_date': end_date,
            'visitors_per_day': visitors_per_day,
            'enquiries_by_status': enquiries_by_status,
            'activity_popularity': activity_popularity,
        },
    )


@admin_required
def reports_export_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="spero_park_bookings_report.csv"'
    writer = csv.writer(response)
    writer.writerow(['Booking Code', 'Visitor Name', 'Email', 'Visit Date', 'Group Size', 'Activity', 'Checked In'])
    for b in VisitBooking.objects.select_related('activity_interest').all():
        writer.writerow([
            b.booking_code,
            b.visitor_name,
            b.visitor_email,
            b.visit_date,
            b.group_size,
            b.activity_interest.name if b.activity_interest else 'General',
            'Yes' if b.checked_in else 'No',
        ])
    return response


@admin_required
def site_settings_edit(request):
    setting = SiteSetting.get_solo()
    if request.method == 'POST':
        form = SiteSettingForm(request.POST, instance=setting)
        if form.is_valid():
            form.save()
            messages.success(request, 'Site settings updated.')
            return redirect('dashboard:site_settings')
    else:
        form = SiteSettingForm(instance=setting)
    return render(request, 'dashboard/site_settings.html', {'form': form})


@admin_required
def audit_log_list(request):
    logs = AuditLog.objects.select_related('user').all()[:100]
    return render(request, 'dashboard/audit_log.html', {'logs': logs})
