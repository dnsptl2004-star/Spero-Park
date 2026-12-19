"""Public views for Enquiry (M09), Feedback (M10), and Visit Registration (M11)."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EnquiryForm, FeedbackForm, VisitBookingForm
from .models import Feedback, VisitBooking


def enquiry_create(request):
    """Contact / Enquiry form (M09)."""
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your enquiry has been submitted.')
            return redirect('visitors:enquiry_create')
    else:
        form = EnquiryForm()
    return render(request, 'visitors/enquiry_form.html', {'form': form})


def feedback_list(request):
    """Display published feedback and allow new feedback submission (M10)."""
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for sharing your feedback!')
            return redirect('visitors:feedback_list')
    else:
        form = FeedbackForm()
    feedbacks = Feedback.objects.filter(is_published=True)[:20]
    return render(request, 'visitors/feedback_list.html', {'form': form, 'feedbacks': feedbacks})


@login_required
def booking_create(request):
    """Visit registration form generating a unique booking code (M11)."""
    if request.method == 'POST':
        form = VisitBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            if request.user.is_authenticated:
                booking.user = request.user
            booking.save()
            return redirect('visitors:booking_success', booking_code=booking.booking_code)
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {
                'visitor_name': request.user.get_full_name() or request.user.username,
                'visitor_email': request.user.email,
            }
        form = VisitBookingForm(initial=initial)
    return render(request, 'visitors/booking_form.html', {'form': form})


def booking_success(request, booking_code):
    """Confirmation page displaying the unique booking code."""
    booking = get_object_or_404(VisitBooking, booking_code=booking_code)
    return render(request, 'visitors/booking_success.html', {'booking': booking})
