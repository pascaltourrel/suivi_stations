# relevages/admin.py
from django.contrib import admin
from .models import StationRelevage, MesureRelevage

@admin.register(StationRelevage)
class StationRelevageAdmin(admin.ModelAdmin):
    list_display = ('nom', 'localisation')
    list_filter = ('nom',)

@admin.register(MesureRelevage)
class MesureRelevageAdmin(admin.ModelAdmin):
    list_display = ('station', 'compteur_heures_pompe_1', 'compteur_heures_pompe_2', 'compteur_heures_pompe_3', 'conso_hc_ete', 'conso_hp_ete', 'conso_hc_hiver', 'conso_hp_hiver', 'date_mesure')
    list_filter = ('station', 'date_mesure')
    date_hierarchy = 'date_mesure'
from django.contrib import admin

# Register your models here.
