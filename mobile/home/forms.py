from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class PhoneForm(forms.ModelForm):
    class Meta:
        model = Phone
        fields = ['name_brand', 'price', 'name']
class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = '__all__'
class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'
class AddressForm(forms.ModelForm):
    class Meta:
        model = Addresses
        fields = '__all__'
class VersionForm(forms.ModelForm):
    class Meta:
        model = version
        fields = '__all__'
class ColorForm(forms.ModelForm):
    class Meta:
        model = Color
        fields = '__all__'
class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
       
class LoginForm(forms.Form):
    username = forms.CharField(
        widget =forms.TextInput(attrs={'class': 'form-control'})
    )
    password = forms.CharField(
        widget = forms.PasswordInput(attrs={'class': 'form-control'})
    )