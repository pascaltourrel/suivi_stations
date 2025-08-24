# step_guillestre/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_stations_step_guillestre, name='liste_stations_step_guillestre'),
    path('<int:station_id>/', views.detail_station_step_guillestre, name='detail_station_step_guillestre'),
    path('<int:station_id>/ajouter_mesure/', views.ajouter_mesure_step_guillestre, name='ajouter_mesure_step_guillestre'),
    path('<int:station_id>/export_mesures/', views.export_mesures_step_guillestre, name='export_mesures_step_guillestre'),
    path('<int:station_id>/export_pdf/', views.export_pdf_reportlab_step_guillestre, name='export_pdf_reportlab_step_guillestre'),
]
