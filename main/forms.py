# main/forms.py
from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError  
from .models import Profile

# ro'yhatdan o'tish
# main/forms.py
from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.ModelForm):
    username = forms.CharField(
        label="Username",
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    first_name = forms.CharField(
        label="Ism",
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    last_name = forms.CharField(
        label="Familiya",
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )
    password = forms.CharField(
        label="Parol",
        required=True,
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )
    confirm_password = forms.CharField(
        label="Parolni tasdiqlash",
        required=True,
        widget=forms.PasswordInput(attrs={"class": "form-control"})
    )

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "password"]

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        username = cleaned_data.get("username")

        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "Parollar bir xil bo‘lishi kerak!")

        if username and User.objects.filter(username=username).exists():
            self.add_error("username", "Bu username allaqachon ishlatilgan!")

        return cleaned_data


# login qismi

class LoginForm(forms.Form):
    username = forms.CharField(label="Username", max_length=150, required=True)
    password = forms.CharField(label="Parol", widget=forms.PasswordInput, required=True)