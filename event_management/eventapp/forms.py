from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking
        fields = ['cus_name', 'cus_ph', 'name']
        labels = {
            'cus_name': 'Full Name',
            'cus_ph': 'Phone Number',
            'name': 'Event Selection',
        }
        widgets = {
            'cus_name':
            forms.TextInput(attrs={
                'class': 'form-control border-0',
                'placeholder': 'e.g. Ram Kumar'
            }),
            'cus_ph':
            forms.TextInput(
                attrs={
                    'class': 'form-control border-0',
                    'placeholder': 'e.g. +9779812345678',
                    'required': 'required'
                }),
            'name':
            forms.Select(attrs={'class': 'form-select border-0'}),
        }
