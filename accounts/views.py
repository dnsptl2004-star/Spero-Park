from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from bookings.models import ActivityBooking, TicketBooking
from park.forms import (
    ActivityForm,
    AttractionForm,
    EventForm,
    FacilityForm,
    GalleryImageForm,
    ParkInfoForm,
)
from park.models import Activity, Attraction, Event, Facility, GalleryImage, ParkInfo, Review
from visitors.models import Enquiry
from .forms import ProfileForm, RegisterForm
from .models import Profile


def _require_admin(user):
    """Raise 403 if user is not an Admin (is_staff)."""
    if not user.is_staff:
        raise PermissionDenied('Admin access required.')


def register_view(request):
    """Visitor registration page."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            email = form.cleaned_data['email']
            base_username = email.split('@')[0]
            username = base_username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f'{base_username}{counter}'
                counter += 1
            user.username = username
            user.first_name = form.cleaned_data['full_name']
            user.email = email
            user.save()
            Profile.objects.create(user=user, phone=form.cleaned_data.get('phone', ''))
            login(request, user, backend='accounts.backends.EmailOrUsernameBackend')
            messages.success(request, 'Account created! Welcome to Spero Park.')
            return redirect('park:home')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile_view(request):
    """View and edit logged-in user's name, email, and phone."""
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            request.user.first_name = form.cleaned_data['full_name']
            request.user.email = form.cleaned_data['email']
            request.user.save()
            profile.phone = form.cleaned_data['phone']
            profile.save()
            messages.success(request, 'Profile updated.')
            return redirect('accounts:profile')
    else:
        form = ProfileForm(
            initial={
                'full_name': request.user.first_name,
                'email': request.user.email,
                'phone': profile.phone,
            }
        )
    return render(request, 'accounts/profile.html', {'form': form})


# --- Admin Views (login_required + is_staff) ---
@login_required
def dashboard(request):
    _require_admin(request.user)
    today = timezone.localdate()
    bookings_today = (
        TicketBooking.objects.filter(visit_date=today).count()
        + ActivityBooking.objects.filter(date=today).count()
    )
    pending_bookings = (
        TicketBooking.objects.filter(status='Pending').count()
        + ActivityBooking.objects.filter(status='Pending').count()
    )
    return render(
        request,
        'accounts/dashboard.html',
        {
            'total_users': User.objects.count(),
            'bookings_today': bookings_today,
            'pending_bookings': pending_bookings,
            'new_enquiries': Enquiry.objects.filter(status='new').count(),
            'total_activities': Activity.objects.count(),
        },
    )


@login_required
def manage_bookings(request):
    _require_admin(request.user)
    status = request.GET.get('status', '').strip()
    date_filter = request.GET.get('date', '').strip()
    tickets = TicketBooking.objects.select_related('user').all()
    activities = ActivityBooking.objects.select_related('user', 'activity').all()
    if status:
        tickets = tickets.filter(status=status)
        activities = activities.filter(status=status)
    if date_filter:
        tickets = tickets.filter(visit_date=date_filter)
        activities = activities.filter(date=date_filter)
    return render(
        request,
        'accounts/manage_bookings.html',
        {
            'tickets': tickets,
            'activities': activities,
            'selected_status': status,
            'selected_date': date_filter,
        },
    )


@login_required
def booking_status(request, kind, pk, new_status):
    _require_admin(request.user)
    model_cls = TicketBooking if kind == 'ticket' else ActivityBooking
    booking = get_object_or_404(model_cls, pk=pk)
    if request.method == 'POST' and new_status in ('Confirmed', 'Cancelled'):
        booking.status = new_status
        booking.save()
        messages.success(request, f'Booking {booking.booking_code} marked as {new_status}.')
    return redirect('accounts:manage_bookings')


@login_required
def booking_delete(request, kind, pk):
    _require_admin(request.user)
    model_cls = TicketBooking if kind == 'ticket' else ActivityBooking
    booking = get_object_or_404(model_cls, pk=pk)
    if request.method == 'POST':
        code = booking.booking_code
        booking.delete()
        messages.success(request, f'Booking {code} removed.')
    return redirect('accounts:manage_bookings')


@login_required
def manage_users(request):
    _require_admin(request.user)
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'accounts/manage_users.html', {'users': users})


@login_required
def toggle_user_active(request, pk):
    _require_admin(request.user)
    target = get_object_or_404(User, pk=pk)
    if request.method == 'POST' and target != request.user:
        target.is_active = not target.is_active
        target.save()
        messages.success(request, f'User {target.username} is now {"Active" if target.is_active else "Inactive"}.')
    return redirect('accounts:manage_users')


@login_required
def park_info_edit(request):
    _require_admin(request.user)
    info = ParkInfo.get_solo()
    if request.method == 'POST':
        form = ParkInfoForm(request.POST, instance=info)
        if form.is_valid():
            form.save()
            messages.success(request, 'Park information updated.')
            return redirect('accounts:dashboard')
    else:
        form = ParkInfoForm(instance=info)
    return render(request, 'accounts/form.html', {'form': form, 'title': 'Edit Park Information'})


CRUD_MODELS = {
    'facility': (Facility, FacilityForm, 'Facilities'),
    'attraction': (Attraction, AttractionForm, 'Attractions'),
    'activity': (Activity, ActivityForm, 'Activities'),
    'event': (Event, EventForm, 'Events'),
    'gallery': (GalleryImage, GalleryImageForm, 'Gallery'),
}


@login_required
def item_list(request, model_key):
    _require_admin(request.user)
    model_cls, _, title = CRUD_MODELS[model_key]
    items = model_cls.objects.all()
    return render(request, 'accounts/item_list.html', {'items': items, 'model_key': model_key, 'title': title})


@login_required
def item_save(request, model_key, pk=None):
    _require_admin(request.user)
    model_cls, form_cls, title = CRUD_MODELS[model_key]
    instance = get_object_or_404(model_cls, pk=pk) if pk else None
    if request.method == 'POST':
        form = form_cls(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, f'{title} item saved.')
            return redirect('accounts:item_list', model_key=model_key)
    else:
        form = form_cls(instance=instance)
    action = 'Edit' if instance else 'Add'
    return render(request, 'accounts/form.html', {'form': form, 'title': f'{action} {title}'})


@login_required
def item_delete(request, model_key, pk):
    _require_admin(request.user)
    model_cls, _, _ = CRUD_MODELS[model_key]
    instance = get_object_or_404(model_cls, pk=pk)
    if request.method == 'POST':
        instance.delete()
        messages.success(request, 'Item deleted.')
        return redirect('accounts:item_list', model_key=model_key)
    return render(request, 'accounts/confirm_delete.html', {'instance': instance, 'model_key': model_key})


@login_required
def enquiry_list(request):
    _require_admin(request.user)
    status = request.GET.get('status', '').strip()
    enquiries = Enquiry.objects.all()
    if status:
        enquiries = enquiries.filter(status=status)
    return render(request, 'accounts/enquiry_list.html', {'enquiries': enquiries, 'selected_status': status})


@login_required
def enquiry_reply(request, pk):
    _require_admin(request.user)
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST':
        reply_text = request.POST.get('reply_text', '').strip()
        if reply_text:
            enquiry.reply_text = reply_text
            enquiry.status = 'replied'
            enquiry.save()
            messages.success(request, 'Reply saved and enquiry marked as Replied.')
            return redirect('accounts:enquiry_list')
    return render(request, 'accounts/enquiry_reply.html', {'enquiry': enquiry})


@login_required
def enquiry_mark(request, pk, status):
    _require_admin(request.user)
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST' and status in ('read', 'replied'):
        enquiry.status = status
        enquiry.save()
        messages.success(request, f'Enquiry marked as {status.title()}.')
    return redirect('accounts:enquiry_list')


@login_required
def enquiry_delete(request, pk):
    _require_admin(request.user)
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST':
        enquiry.delete()
        messages.success(request, 'Enquiry deleted.')
    return redirect('accounts:enquiry_list')


@login_required
def moderate_reviews(request):
    _require_admin(request.user)
    reviews = Review.objects.select_related('user', 'activity', 'attraction').all()
    return render(request, 'accounts/moderate_reviews.html', {'reviews': reviews})


@login_required
def toggle_review(request, pk):
    _require_admin(request.user)
    rev = get_object_or_404(Review, pk=pk)
    if request.method == 'POST':
        rev.is_visible = not rev.is_visible
        rev.save()
        messages.success(request, 'Review visibility updated.')
    return redirect('accounts:moderate_reviews')


@login_required
def reports(request):
    _require_admin(request.user)
    tickets_by_day = TicketBooking.objects.values('visit_date').annotate(count=Count('id')).order_by('-visit_date')
    activities_report = ActivityBooking.objects.values('activity__name').annotate(count=Count('id')).order_by('-count')
    return render(
        request,
        'accounts/reports.html',
        {'tickets_by_day': tickets_by_day, 'activities_report': activities_report},
    )
