from django import forms
from .models import Activity, Attraction, Facility, ParkInfo


class _BootstrapMixin:
    """Apply Bootstrap 5 classes to all form fields."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'


class ParkInfoForm(_BootstrapMixin, forms.ModelForm):
    class Meta:
        model = ParkInfo
        fields = ['name', 'description', 'address', 'phone', 'email', 'opening_hours']


class FacilityForm(_BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Facility
        fields = ['name', 'description', 'image', 'is_active']


class AttractionForm(_BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Attraction
        fields = ['name', 'description', 'image', 'location_note', 'is_active']


class ActivityForm(_BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Activity
        fields = ['name', 'description', 'image', 'timing', 'price', 'age_limit', 'is_active']
