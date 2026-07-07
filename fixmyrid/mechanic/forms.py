from django import forms
from .models import MechanicProfile


class MechanicProfileForm(forms.ModelForm):
    class Meta:
        model = MechanicProfile
        fields = ['shop_name', 'specialization', 'experience', 'address', 'latitude', 'longitude', 'profile_photo']
        widgets = {
            'shop_name': forms.TextInput(attrs={'class': 'form-control'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control'}),
            'experience': forms.NumberInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control'}),
            'profile_photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class AvailabilityForm(forms.ModelForm):
    class Meta:
        model = MechanicProfile
        fields = ['status']
        widgets = {'status': forms.Select(attrs={'class': 'form-select'})}
