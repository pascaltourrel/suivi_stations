# suivi_stations/views.py
from django.shortcuts import render

def accueil(request):
    return render(request, 'accueil.html')
