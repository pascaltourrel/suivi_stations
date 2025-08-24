# releves_hebdomadaires/forms.py
from django import forms
from .models import MesureReleveHebdomadaire

class MesureReleveHebdomadaireForm(forms.ModelForm):
    class Meta:
        model = MesureReleveHebdomadaire
        fields = ['date_mesure', 'ph_eaux_brutes', 'oxygene_eaux_brutes', 'resistivite_eaux_brutes', 'ph_eaux_traitees', 'oxygene_eaux_traitees', 'resistivite_eaux_traitees', 'ammonium_eaux_traitees', 'siccite', 'siccite_bennes', 'dco', 'cpt_eau', 'hph', 'hch', 'hpe', 'hce']
