from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from tweet.models import Tweet
from ckeditor.widgets import CKEditorWidget


class AdminAddUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']

class AdminEditUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active']
