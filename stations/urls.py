# stations/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_stations, name='liste_stations'),
    path('<int:station_id>/', views.detail_station, name='detail_station'),
    path('<int:station_id>/ajouter_mesure/', views.ajouter_mesure, name='ajouter_mesure'),
    path('<int:station_id>/export_mesures/', views.export_mesures, name='export_mesures'),
]
