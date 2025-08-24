# releves_hebdomadaires/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_stations_releve_hebdomadaire, name='liste_stations_releve_hebdomadaire'),
    path('<int:station_id>/', views.detail_station_releve_hebdomadaire, name='detail_station_releve_hebdomadaire'),
    path('<int:station_id>/ajouter_mesure/', views.ajouter_mesure_releve_hebdomadaire, name='ajouter_mesure_releve_hebdomadaire'),
    path('<int:station_id>/export_mesures/', views.export_mesures_releve_hebdomadaire, name='export_mesures_releve_hebdomadaire'),
    path('station/<int:station_id>/export/pdf/', views.export_mesures_pdf, name='export_mesures_releve_hebdomadaire_pdf'),
]
