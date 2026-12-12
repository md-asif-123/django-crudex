from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import CrudUser

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model= User
        fields = ['username', 'email', 'password1', 'password2']

# class EmployeeEditForm(forms.ModelForm):
#     class Meta:
#         model = CrudUser
#         fields = ['name', 'email', 'address', 'user_photo', 'password']
