from django import forms
from .models import ServiceRequest


class BookingForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['description']
        widgets = {
            'description': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3,
                'placeholder': 'Describe the issue in a bit more detail (optional)'
            }),
        }
