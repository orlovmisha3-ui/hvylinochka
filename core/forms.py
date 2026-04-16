from django import forms
from .models import Delivery
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = [
            'first_name',
            'last_name',
            'phone',
            'email',
            'address',
            'order_details',
            'latitude',
            'longitude',
        ]


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')