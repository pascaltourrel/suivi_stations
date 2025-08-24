# step_guillestre/admin.py
from django.contrib import admin
from .models import StationStepGuillestre, MesureStepGuillestre

@admin.register(StationStepGuillestre)
class StationStepGuillestreAdmin(admin.ModelAdmin):
    list_display = ('nom', 'localisation')
    list_filter = ('nom',)

@admin.register(MesureStepGuillestre)
class MesureStepGuillestreAdmin(admin.ModelAdmin):
    list_display = ('station', 'nombre_bachee_lit_1', 'nombre_bachee_lit_2', 'compteur_eau', 'date_mesure')
    list_filter = ('station', 'date_mesure')
    date_hierarchy = 'date_mesure'
from django.contrib import admin

# Register your models here.
