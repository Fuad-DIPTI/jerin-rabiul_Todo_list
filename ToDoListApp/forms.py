from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from .models import Task


class UserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class AuthForm(AuthenticationForm):
    pass


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = ["title", "description", "priority", "due_date"]

        widgets = {"due_date": forms.DateInput(attrs={"type": "date"})}
