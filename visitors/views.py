from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import EnquiryForm


def enquiry_create(request):
    """Public enquiry/contact form."""
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your enquiry has been submitted.')
            return redirect('visitors:enquiry_create')
    else:
        form = EnquiryForm()
    return render(request, 'visitors/enquiry_form.html', {'form': form})
