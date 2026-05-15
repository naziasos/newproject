from django import forms
from . models import App
class AddApp(forms.ModelForm):
    class Meta:
        model=App
        fields=['name','category']