# stations/admin.py
from django.contrib import admin
from .models import Station, MesureNappe

@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
    list_display = ('nom', 'type', 'localisation', 'seuil_alerte')
    list_filter = ('type',)

@admin.register(MesureNappe)
class MesureNappeAdmin(admin.ModelAdmin):
    list_display = ('station', 'niveau_eau', 'date_mesure')
    list_filter = ('station', 'date_mesure')
    date_hierarchy = 'date_mesure'

