# relevages/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_stations_relevage, name='liste_stations_relevage'),
    path('<int:station_id>/', views.detail_station_relevage, name='detail_station_relevage'),
    path('<int:station_id>/ajouter_mesure/', views.ajouter_mesure_relevage, name='ajouter_mesure_relevage'),
    path('<int:station_id>/export_mesures/', views.export_mesures_relevage, name='export_mesures_relevage'),
    path('<int:station_id>/export_calculs_pdf/', views.export_calculs_pdf, name='export_calculs_pdf'),
]
