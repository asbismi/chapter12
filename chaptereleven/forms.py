from django import forms
from .models import Customer  # Make sure you have a Customer model

class ChapterElevenForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email']
