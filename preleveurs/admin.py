from django.contrib import admin
# Ancienne ligne qui cause l'erreur :
# from .models import StationPreleveur, MesurePreleveur

# Remplacez-la par la bonne importation :
from .models import Station, Verification

# Enregistrez vos modèles pour les afficher dans l'interface d'administration Django
admin.site.register(Station)
admin.site.register(Verification)