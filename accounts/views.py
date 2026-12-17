"""Account views: register, login, logout, my_bookings."""
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render
from visitors.models import VisitBooking
from .forms import VisitorRegisterForm


def register(request):
    """Register a new Visitor account and assign Visitor group."""
    if request.method == 'POST':
        form = VisitorRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            visitor_group, _ = Group.objects.get_or_create(name='Visitor')
            user.groups.add(visitor_group)
            login(request, user)
            messages.success(request, 'Welcome! Your visitor account has been created.')
            return redirect('core:home')
    else:
        form = VisitorRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def my_bookings(request):
    """Display bookings made by the logged-in user."""
    bookings = VisitBooking.objects.filter(user=request.user)
    return render(request, 'accounts/my_bookings.html', {'bookings': bookings})
