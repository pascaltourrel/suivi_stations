# relevages/forms.py
from django import forms
from .models import MesureRelevage

class MesureRelevageForm(forms.ModelForm):
    class Meta:
        model = MesureRelevage
        fields = ['compteur_heures_pompe_1', 'compteur_heures_pompe_2', 'compteur_heures_pompe_3', 'conso_hc_ete', 'conso_hp_ete', 'conso_hc_hiver', 'conso_hp_hiver', 'date_mesure']
