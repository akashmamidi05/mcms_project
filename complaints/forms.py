from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Complaint


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")


class OTPForm(forms.Form):
    code = forms.RegexField(regex=r"^\d{6}$", max_length=6, min_length=6, label="6-digit verification code")


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ("title", "department", "description", "location", "image")
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}
