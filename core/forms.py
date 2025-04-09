from django import forms
from .models import Module, Assignment, AssessmentMark, MoodCheck
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class ModuleForm(forms.ModelForm):
    class Meta:
        model = Module
        fields = ['code', 'name', 'semester']

class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['module', 'title', 'description', 'due_date']

class AssessmentMarkForm(forms.ModelForm):
    class Meta:
        model = AssessmentMark
        fields = ['module', 'assessment_type', 'title', 'date', 'score', 'total', 'weight', 'feedback']


class MoodCheckForm(forms.ModelForm):
    class Meta:
        model = MoodCheck
        fields = ['mood', 'stress_level', 'note']
        widgets = {
            'mood': forms.Select(attrs={'class': 'form-select'}),
            'stress_level': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class MoodCheckForm(forms.ModelForm):
    class Meta:
        model = MoodCheck
        fields = ['mood', 'stress_level', 'note']
        widgets = {
            'mood': forms.Select(attrs={'class': 'form-control'}),
            'stress_level': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 10}),
            'note': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Anything you want to note...'}),
        }