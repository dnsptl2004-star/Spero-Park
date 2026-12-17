"""Visitor-facing forms with Bootstrap classes and honeypot spam protection."""
from django import forms
from django.utils import timezone
from .models import Enquiry, Feedback, VisitBooking


class HoneypotMixin(forms.Form):
    """Hidden honeypot field; bots that fill it are rejected."""
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'hp-field', 'tabindex': '-1', 'autocomplete': 'off'}))

    def clean_website(self):
        if self.cleaned_data.get('website'):
            raise forms.ValidationError('Spam submission detected.')
        return ''


class EnquiryForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'required': True}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'required': True}),
        }


class FeedbackForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['visitor_name', 'email', 'rating', 'comment']
        widgets = {
            'visitor_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'rating': forms.Select(
                choices=[(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(5, 0, -1)],
                attrs={'class': 'form-select'},
            ),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'required': True}),
        }


class VisitBookingForm(HoneypotMixin, forms.ModelForm):
    class Meta:
        model = VisitBooking
        fields = ['visitor_name', 'visitor_email', 'visitor_phone', 'visit_date', 'group_size', 'activity_interest', 'notes']
        widgets = {
            'visitor_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'visitor_email': forms.EmailInput(attrs={'class': 'form-control', 'required': True}),
            'visitor_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'visit_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'required': True}),
            'group_size': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 100, 'required': True}),
            'activity_interest': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

    def clean_visit_date(self):
        visit_date = self.cleaned_data['visit_date']
        if visit_date < timezone.localdate():
            raise forms.ValidationError('Visit date cannot be in the past.')
        return visit_date
