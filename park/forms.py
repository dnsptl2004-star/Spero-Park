from django import forms
from .models import Activity, Attraction, Event, Facility, GalleryImage, ParkInfo, Review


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
        fields = ['name', 'description', 'address', 'phone', 'email', 'opening_hours', 'adult_price', 'child_price']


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


class EventForm(_BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'is_active']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'})}


class GalleryImageForm(_BootstrapMixin, forms.ModelForm):
    existing_image = forms.ChoiceField(
        required=False,
        label='Or pick an existing image (Activities / Facilities / Attractions)',
    )

    class Meta:
        model = GalleryImage
        fields = ['title', 'image', 'is_active']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].required = False
        self.fields['image'].required = False
        choices = [('', '--- Upload a new image above ---')]
        for model_cls, label in [(Activity, 'Activity'), (Facility, 'Facility'), (Attraction, 'Attraction')]:
            for obj in model_cls.objects.exclude(image='').exclude(image__isnull=True):
                choices.append((obj.image.name, f'{label}: {obj}'))
        self.fields['existing_image'].choices = choices
        self.fields['existing_image'].widget.attrs['class'] = 'form-select'

    def clean(self):
        cleaned = super().clean()
        if not cleaned.get('image') and not cleaned.get('existing_image') and not self.instance.pk:
            raise forms.ValidationError('Please upload an image or pick an existing image.')
        return cleaned

    def save(self, commit=True):
        instance = super().save(commit=False)
        existing = self.cleaned_data.get('existing_image')
        if existing and not self.files.get('image'):
            instance.image = existing
            if not self.cleaned_data.get('title') or self.cleaned_data.get('title') == self.initial.get('title'):
                label = dict(self.fields['existing_image'].choices).get(existing, 'Park Photo')
                instance.title = label.split(': ', 1)[-1]
        if not instance.title:
            instance.title = 'Park Photo'
        if commit:
            instance.save()
        return instance


class ReviewForm(_BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(choices=[(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(5, 0, -1)]),
            'comment': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Share your experience...'}),
        }
