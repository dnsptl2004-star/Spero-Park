from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from park.forms import ActivityForm, AttractionForm, FacilityForm, ParkInfoForm
from park.models import Activity, Attraction, Facility, ParkInfo
from visitors.models import Enquiry


@login_required
def dashboard(request):
    """Simple admin dashboard showing counts."""
    return render(
        request,
        'accounts/dashboard.html',
        {
            'facility_count': Facility.objects.count(),
            'attraction_count': Attraction.objects.count(),
            'activity_count': Activity.objects.count(),
            'new_enquiry_count': Enquiry.objects.filter(status='new').count(),
        },
    )


@login_required
def park_info_edit(request):
    """Edit general Park Information."""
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


# --- Generic CRUD helpers for Facility, Attraction, Activity ---
CRUD_MODELS = {
    'facility': (Facility, FacilityForm, 'Facilities'),
    'attraction': (Attraction, AttractionForm, 'Attractions'),
    'activity': (Activity, ActivityForm, 'Activities'),
}


@login_required
def item_list(request, model_key):
    model_cls, _, title = CRUD_MODELS[model_key]
    items = model_cls.objects.all()
    return render(request, 'accounts/item_list.html', {'items': items, 'model_key': model_key, 'title': title})


@login_required
def item_save(request, model_key, pk=None):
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
    model_cls, _, title = CRUD_MODELS[model_key]
    instance = get_object_or_404(model_cls, pk=pk)
    if request.method == 'POST':
        instance.delete()
        messages.success(request, f'{title} item deleted.')
        return redirect('accounts:item_list', model_key=model_key)
    return render(request, 'accounts/confirm_delete.html', {'instance': instance, 'model_key': model_key})


# --- Enquiries management ---
@login_required
def enquiry_list(request):
    enquiries = Enquiry.objects.all()
    return render(request, 'accounts/enquiry_list.html', {'enquiries': enquiries})


@login_required
def enquiry_mark(request, pk, status):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST' and status in ('read', 'replied'):
        enquiry.status = status
        enquiry.save()
        messages.success(request, f'Enquiry marked as {status.title()}.')
    return redirect('accounts:enquiry_list')


@login_required
def enquiry_delete(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    if request.method == 'POST':
        enquiry.delete()
        messages.success(request, 'Enquiry deleted.')
    return redirect('accounts:enquiry_list')
