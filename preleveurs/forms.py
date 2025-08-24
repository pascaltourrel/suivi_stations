from django import forms
from .models import Station, Verification

class StationForm(forms.ModelForm):
    class Meta:
        model = Station
        fields = ['nom', 'longueur_tuyau_m', 'diametre_tuyau_mm', 'hauteur_aspiration_m']

class VerificationForm(forms.ModelForm):
    class Meta:
        model = Verification
        exclude = ['station', 'date_verification']