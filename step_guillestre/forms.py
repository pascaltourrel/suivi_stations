# step_guillestre/forms.py
from django import forms
from .models import MesureStepGuillestre

class MesureStepGuillestreForm(forms.ModelForm):
    class Meta:
        model = MesureStepGuillestre
        fields = ['nombre_bachee_lit_1', 'nombre_bachee_lit_2', 'compteur_eau', 'date_mesure']
