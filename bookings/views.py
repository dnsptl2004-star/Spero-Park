import re
from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from park.models import ParkInfo
from .forms import ActivityBookingForm, TicketBookingForm
from .models import ActivityBooking, TicketBooking


def _extract_price(price_text):
    """Extract numeric price from strings like 'Rs. 100' or 'Free'."""
    match = re.search(r'(\d+(?:\.\d+)?)', str(price_text))
    return Decimal(match.group(1)) if match else Decimal('0.00')


@login_required
def book_now(request):
    """Landing page to choose Park Entry Ticket or Activity Booking."""
    return render(request, 'bookings/book_now.html')


@login_required
def book_ticket(request):
    """Book a park entry ticket (adults + children)."""
    info = ParkInfo.get_solo()
    if request.method == 'POST':
        form = TicketBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.total_price = (booking.adults * info.adult_price) + (booking.children * info.child_price)
            booking.save()
            return redirect('bookings:test_payment', kind='ticket', booking_code=booking.booking_code)
    else:
        form = TicketBookingForm()
    return render(request, 'bookings/book_ticket.html', {'form': form, 'park_info': info})


@login_required
def book_activity(request):
    """Book a specific park activity."""
    if request.method == 'POST':
        form = ActivityBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            unit_price = _extract_price(booking.activity.price)
            booking.total_price = unit_price * booking.people
            booking.save()
            return redirect('bookings:test_payment', kind='activity', booking_code=booking.booking_code)
    else:
        form = ActivityBookingForm()
    return render(request, 'bookings/book_activity.html', {'form': form})


@login_required
def my_bookings(request):
    """Show visitor's ticket and activity bookings with status."""
    tickets = TicketBooking.objects.filter(user=request.user)
    activities = ActivityBooking.objects.filter(user=request.user).select_related('activity')
    return render(
        request,
        'bookings/my_bookings.html',
        {'tickets': tickets, 'activities': activities},
    )


@login_required
def cancel_ticket(request, pk):
    booking = get_object_or_404(TicketBooking, pk=pk, user=request.user)
    if request.method == 'POST' and booking.status == 'Pending':
        booking.status = 'Cancelled'
        booking.save()
        messages.info(request, f'Ticket booking {booking.booking_code} has been cancelled.')
    return redirect('bookings:my_bookings')


@login_required
def cancel_activity(request, pk):
    booking = get_object_or_404(ActivityBooking, pk=pk, user=request.user)
    if request.method == 'POST' and booking.status == 'Pending':
        booking.status = 'Cancelled'
        booking.save()
        messages.info(request, f'Activity booking {booking.booking_code} has been cancelled.')
    return redirect('bookings:my_bookings')


@login_required
def test_payment(request, kind, booking_code):
    """Simulated test payment page (no real payment gateway)."""
    if kind == 'ticket':
        booking = get_object_or_404(TicketBooking, booking_code=booking_code, user=request.user)
    else:
        booking = get_object_or_404(ActivityBooking, booking_code=booking_code, user=request.user)

    if request.method == 'POST':
        mode = request.POST.get('mode')
        if mode == 'online_test':
            booking.payment_status = 'Payment Completed'
            booking.status = 'Confirmed'
            booking.save()
            messages.success(request, f'Test payment successful for {booking.booking_code}!')
        else:
            messages.info(request, 'Booking saved. Please pay at the park entrance.')
        return redirect('bookings:confirmation', kind=kind, booking_code=booking.booking_code)

    return render(request, 'bookings/test_payment.html', {'booking': booking, 'kind': kind})


@login_required
def booking_confirmation(request, kind, booking_code):
    """Printable booking confirmation page."""
    if kind == 'ticket':
        booking = get_object_or_404(TicketBooking, booking_code=booking_code, user=request.user)
    else:
        booking = get_object_or_404(ActivityBooking, booking_code=booking_code, user=request.user)
    return render(request, 'bookings/confirmation.html', {'booking': booking, 'kind': kind})
