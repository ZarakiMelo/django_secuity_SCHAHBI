from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
    admin_code = forms.CharField(
        label="Code d'inscription (optionnel)",
        required=False,
        widget=forms.TextInput(attrs={'placeholder': "Code d'inscription (admin ou gestion-stock)"})
    )

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2', 'admin_code') 