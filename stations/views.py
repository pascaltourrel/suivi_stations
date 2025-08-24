
# stations/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Station, MesureNappe
from .forms import MesureNappeForm
import matplotlib.pyplot as plt
import io
import base64
import csv
from django.http import HttpResponse

@login_required
def liste_stations(request):
    stations = Station.objects.all()
    return render(request, 'stations/liste.html', {'stations': stations})

@login_required
# stations/views.py
def detail_station(request, station_id):
    station = Station.objects.get(id=station_id)
    mesures = MesureNappe.objects.filter(station=station).order_by('date_mesure')

    # Vérifier les alertes
    alertes = []
    for mesure in mesures:
        if mesure.niveau_eau > station.seuil_alerte:
            alertes.append(mesure)

    # Générer le graphique
    plt.figure(figsize=(10, 5))
    plt.plot([mesure.date_mesure for mesure in mesures], [mesure.niveau_eau for mesure in mesures], marker='o')
    plt.xlabel('Date')
    plt.ylabel("Niveau d'eau (m)")
    plt.title(f"Niveau d'eau pour {station.nom}")
    plt.grid(True)

    # Convertir le graphique en image base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    graph = base64.b64encode(image_png).decode('utf-8')
    buffer.close()

    return render(request, 'stations/detail.html', {'station': station, 'mesures': mesures, 'graph': graph, 'alertes': alertes})



@login_required
def ajouter_mesure(request, station_id):
    station = Station.objects.get(id=station_id)
    if request.method == 'POST':
        form = MesureNappeForm(request.POST, request.FILES)
        if form.is_valid():
            mesure = form.save(commit=False)
            mesure.station = station
            mesure.save()
            return redirect('detail_station', station_id=station.id)
    else:
        form = MesureNappeForm()
    return render(request, 'stations/ajouter_mesure.html', {'form': form, 'station': station})





@login_required
def export_mesures(request, station_id):
    station = Station.objects.get(id=station_id)
    mesures = MesureNappe.objects.filter(station=station).order_by('date_mesure')

    # Créer un fichier CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{station.nom}_mesures.csv"'

    writer = csv.writer(response)
    writer.writerow(['Date', "Niveau d'eau (m)"])

    for mesure in mesures:
        writer.writerow([mesure.date_mesure, mesure.niveau_eau])

    return response