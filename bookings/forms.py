from django import forms
from django.utils import timezone
from .models import ActivityBooking, TicketBooking


class TicketBookingForm(forms.ModelForm):
    class Meta:
        model = TicketBooking
        fields = ['visit_date', 'adults', 'children']
        widgets = {
            'visit_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'adults': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'children': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }

    def clean_visit_date(self):
        visit_date = self.cleaned_data['visit_date']
        if visit_date < timezone.localdate():
            raise forms.ValidationError('Visit date cannot be in the past.')
        return visit_date


class ActivityBookingForm(forms.ModelForm):
    class Meta:
        model = ActivityBooking
        fields = ['activity', 'date', 'time_slot', 'people']
        widgets = {
            'activity': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time_slot': forms.Select(attrs={'class': 'form-select'}),
            'people': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

    def clean_date(self):
        d = self.cleaned_data['date']
        if d < timezone.localdate():
            raise forms.ValidationError('Booking date cannot be in the past.')
        return d
