from django import forms
from .models import Tweet, User, Category, Profile
from django.contrib.auth.forms import UserCreationForm
from ckeditor.widgets import CKEditorWidget

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_photo', 'bio', 'location', 'birth_date']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
        }
        
class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']   # visible but disabled

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Disable fields
        self.fields['username'].disabled = True
        self.fields['email'].disabled = True

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['title', 'category', 'text', 'photo']
        widgets = {
            # Apply the CKEditorWidget to the 'text' field using the 'default' config
            'text': CKEditorWidget(config_name='default'), 
        }
class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username' ,'email', 'password1', 'password2')
