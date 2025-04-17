# In your forms.py
from django import forms
from .models import User  # Adjust if using a custom user model

class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']  # Adjust the fields as per your model
