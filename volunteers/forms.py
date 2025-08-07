from django import forms
from .models import Volunteer, Event

class LoginForm(forms.Form):
    """
    Custom login form
    """
    username = forms.CharField(
        widget=forms.TextInput(
            attrs={'class': 'form-control', 'placeholder': 'Username'}
        )
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={'class': 'form-control', 'placeholder': 'Password'}
        )
    )

class VolunteerForm(forms.ModelForm):
    """
    Form for volunteer registration
    """
    class Meta:
        model = Volunteer
        fields = ['full_name', 'email', 'phone_number', 'address', 'event']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Address', 'rows': 3}),
            'event': forms.Select(attrs={'class': 'form-control'}),
        }

class EventForm(forms.ModelForm):
    """
    Form for event creation
    """
    class Meta:
        model = Event
        fields = ['name', 'description', 'date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Event Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Description', 'rows': 4}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
