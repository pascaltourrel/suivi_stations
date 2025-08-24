# releves_hebdomadaires/admin.py
from django.contrib import admin
from .models import StationReleveHebdomadaire, MesureReleveHebdomadaire

@admin.register(StationReleveHebdomadaire)
class StationReleveHebdomadaireAdmin(admin.ModelAdmin):
    list_display = ('nom', 'localisation')
    list_filter = ('nom',)

@admin.register(MesureReleveHebdomadaire)
class MesureReleveHebdomadaireAdmin(admin.ModelAdmin):
    list_display = ('station', 'date_mesure', 'ph_eaux_brutes', 'oxygene_eaux_brutes', 'resistivite_eaux_brutes', 'ph_eaux_traitees', 'oxygene_eaux_traitees', 'resistivite_eaux_traitees', 'ammonium_eaux_traitees', 'siccite', 'siccite_bennes', 'dco', 'cpt_eau', 'hph', 'hch', 'hpe', 'hce')
    list_filter = ('station', 'date_mesure')
    date_hierarchy = 'date_mesure'

