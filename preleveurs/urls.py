from django.urls import path
from . import views

urlpatterns = [
    # URLs pour les stations
    path('', views.station_list, name='station_list'),
    path('stations/<int:pk>/', views.station_detail, name='station_detail'),
    path('stations/new/', views.station_create, name='station_create'),
    path('stations/<int:pk>/edit/', views.station_update, name='station_update'),
    path('stations/<int:pk>/delete/', views.station_delete, name='station_delete'),

    # URLs pour les vérifications
    path('stations/<int:station_pk>/verifications/new/', views.verification_create, name='verification_create'),
    path('verifications/<int:pk>/', views.verification_detail, name='verification_detail'),
    path('verifications/<int:pk>/edit/', views.verification_update, name='verification_update'),
    path('verifications/<int:pk>/delete/', views.verification_delete, name='verification_delete'),


    # URL pour la vue PDF avec ReportLab
    path('verifications/<int:pk>/reportlab_pdf/', views.verification_pdf_reportlab, name='verification_pdf_reportlab'),
]