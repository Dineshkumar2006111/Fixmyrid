from django import forms
from .models import Vehicle


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ['vehicle_type', 'brand', 'model', 'registration_number']
        widgets = {
            'vehicle_type': forms.Select(attrs={'class': 'form-select'}),
            'brand': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Honda'}),
            'model': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Activa 6G'}),
            'registration_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. TN 09 AB 1234'}),
        }


class FindMechanicForm(forms.Form):
    location = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your current location / address'})
    )
    latitude = forms.FloatField(widget=forms.HiddenInput(), required=False)
    longitude = forms.FloatField(widget=forms.HiddenInput(), required=False)
    vehicle = forms.ModelChoiceField(queryset=Vehicle.objects.none(), widget=forms.Select(attrs={'class': 'form-select'}))
    radius_km = forms.IntegerField(
        initial=10, min_value=1, max_value=50,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )

    def __init__(self, *args, customer=None, **kwargs):
        super().__init__(*args, **kwargs)
        if customer is not None:
            self.fields['vehicle'].queryset = Vehicle.objects.filter(customer=customer)
