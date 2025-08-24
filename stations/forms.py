# stations/forms.py
from django import forms
from .models import MesureNappe

class MesureNappeForm(forms.ModelForm):
    class Meta:
        model = MesureNappe
        fields = ['niveau_eau', 'date_mesure', 'photo']
