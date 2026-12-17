"""Forms for Staff & Admin Portal."""
from django import forms
from core.models import SiteSetting
from park.models import Activity, Attraction, Event, FAQ, Facility, Notice
from visitors.models import Enquiry


class _BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.setdefault('class', 'form-check-input')
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.setdefault('class', 'form-select')
            else:
                field.widget.attrs.setdefault('class', 'form-control')


class EnquiryReplyForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['status', 'admin_reply']
        widgets = {'admin_reply': forms.Textarea(attrs={'rows': 4})}


class SiteSettingForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = SiteSetting
        fields = [
            'park_name', 'tagline', 'about_text', 'history', 'mission',
            'timings', 'address', 'phone', 'email', 'how_to_reach',
        ]
        widgets = {
            'about_text': forms.Textarea(attrs={'rows': 3}),
            'history': forms.Textarea(attrs={'rows': 3}),
            'mission': forms.Textarea(attrs={'rows': 2}),
            'address': forms.Textarea(attrs={'rows': 2}),
            'how_to_reach': forms.Textarea(attrs={'rows': 2}),
        }


class FacilityForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Facility
        fields = ['name', 'category', 'description', 'location_note', 'is_active']


class AttractionForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Attraction
        fields = ['name', 'category', 'description', 'image', 'is_published']


class ActivityForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Activity
        fields = ['name', 'timing', 'age_limit', 'fee_info', 'description', 'image', 'is_published']


class EventForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'event_date', 'venue', 'description', 'image', 'is_published']
        widgets = {'event_date': forms.DateTimeInput(attrs={'type': 'datetime-local'})}


class NoticeForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Notice
        fields = ['title', 'notice_type', 'message', 'expiry_date', 'is_active']
        widgets = {'expiry_date': forms.DateInput(attrs={'type': 'date'})}


class FAQForm(_BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = FAQ
        fields = ['question', 'answer', 'order', 'is_published']
