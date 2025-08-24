# releves_hebdomadaires/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import StationReleveHebdomadaire, MesureReleveHebdomadaire
from .forms import MesureReleveHebdomadaireForm
import matplotlib.pyplot as plt
import io
import base64
import csv
from django.http import HttpResponse

def liste_stations_releve_hebdomadaire(request):
    stations = StationReleveHebdomadaire.objects.all()
    return render(request, 'releves_hebdomadaires/liste.html', {'stations': stations})

def detail_station_releve_hebdomadaire(request, station_id):
    station = StationReleveHebdomadaire.objects.get(id=station_id)
    mesures = MesureReleveHebdomadaire.objects.filter(station=station).order_by('date_mesure')

    # Générer le graphique
    plt.figure(figsize=(10, 5))
    plt.plot([mesure.date_mesure for mesure in mesures], [mesure.ph_eaux_brutes for mesure in mesures], marker='o', label='PH eaux brutes')
    plt.plot([mesure.date_mesure for mesure in mesures], [mesure.oxygene_eaux_brutes for mesure in mesures], marker='o', label='Oxygène eaux brutes')
    plt.plot([mesure.date_mesure for mesure in mesures], [mesure.resistivite_eaux_brutes for mesure in mesures], marker='o', label='Résistivité eaux brutes')
    plt.xlabel('Date')
    plt.ylabel('Valeur')
    plt.title(f'Mesures pour {station.nom}')
    plt.legend()
    plt.grid(True)

    # Convertir le graphique en image base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    graph = base64.b64encode(image_png).decode('utf-8')
    buffer.close()

    return render(request, 'releves_hebdomadaires/detail.html', {'station': station, 'mesures': mesures, 'graph': graph})

def ajouter_mesure_releve_hebdomadaire(request, station_id):
    station = StationReleveHebdomadaire.objects.get(id=station_id)
    if request.method == 'POST':
        form = MesureReleveHebdomadaireForm(request.POST)
        if form.is_valid():
            mesure = form.save(commit=False)
            mesure.station = station
            mesure.save()
            return redirect('detail_station_releve_hebdomadaire', station_id=station.id)
    else:
        form = MesureReleveHebdomadaireForm()
    return render(request, 'releves_hebdomadaires/ajouter_mesure.html', {'form': form, 'station': station})

def export_mesures_releve_hebdomadaire(request, station_id):
    station = StationReleveHebdomadaire.objects.get(id=station_id)
    mesures = MesureReleveHebdomadaire.objects.filter(station=station).order_by('date_mesure')

    # Créer un fichier CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{station.nom}_mesures.csv"'

    writer = csv.writer(response)
    writer.writerow(['Date', 'PH eaux brutes', 'Oxygène eaux brutes', 'Résistivité eaux brutes', 'PH eaux traitées', 'Oxygène eaux traitées', 'Résistivité eaux traitées', 'Ammonium eaux traitées', 'Siccité', 'Siccité bennes', 'DCO', 'Compteur d\'eau', 'HPH', 'HCH', 'HPE', 'HCE'])

    for mesure in mesures:
        writer.writerow([mesure.date_mesure, mesure.ph_eaux_brutes, mesure.oxygene_eaux_brutes, mesure.resistivite_eaux_brutes, mesure.ph_eaux_traitees, mesure.oxygene_eaux_traitees, mesure.resistivite_eaux_traitees, mesure.ammonium_eaux_traitees, mesure.siccite, mesure.siccite_bennes, mesure.dco, mesure.cpt_eau, mesure.hph, mesure.hch, mesure.hpe, mesure.hce])

    return response





# releves_hebdomadaires/views.py

from django.shortcuts import get_object_or_404
from django.http import HttpResponse
# Imports pour ReportLab
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
import io

# N'oubliez pas d'importer vos modèles
from .models import StationReleveHebdomadaire, MesureReleveHebdomadaire

def export_mesures_pdf(request, station_id):
    # Création d'un tampon en mémoire pour le fichier PDF
    buffer = io.BytesIO()

    # Le document PDF
    doc = SimpleDocTemplate(buffer, pagesize=landscape(letter))
    elements = []
    styles = getSampleStyleSheet()

    station = get_object_or_404(StationReleveHebdomadaire, pk=station_id)
    mesures = MesureReleveHebdomadaire.objects.filter(station=station).order_by('date_mesure')

    # Ajout du titre
    title = f"Rapport de Relevés pour la station {station.nom}"
    elements.append(Paragraph(title, styles['h1']))
    elements.append(Paragraph("<br/>", styles['Normal']))

    # Préparation des données pour le tableau
    header = [
        "Date", "PH EB", "O2 EB", "Résistivité EB", "PH ET", 
        "O2 ET", "Résistivité ET", "NH4 ", "Siccité", 
        "Siccité bennes", "DCO", "Cpt eau", "HPH", "HCH", "HPE", "HCE"
    ]
    data = [header]
    for mesure in mesures:
        row = [
            str(mesure.date_mesure),
            str(mesure.ph_eaux_brutes),
            str(mesure.oxygene_eaux_brutes),
            str(mesure.resistivite_eaux_brutes),
            str(mesure.ph_eaux_traitees),
            str(mesure.oxygene_eaux_traitees),
            str(mesure.resistivite_eaux_traitees),
            str(mesure.ammonium_eaux_traitees),
            str(mesure.siccite),
            str(mesure.siccite_bennes),
            str(mesure.dco),
            str(mesure.cpt_eau),
            str(mesure.hph),
            str(mesure.hch),
            str(mesure.hpe),
            str(mesure.hce)
        ]
        data.append(row)

    # Création et style du tableau
    table_style = TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#CCCCCC')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#E5E5E5')),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BOX', (0, 0), (-1, -1), 1, colors.black)
    ])

    # S'assurer que le tableau ne dépasse pas la page
    col_widths = [None] * 16
    table = Table(data, colWidths=col_widths)
    table.setStyle(table_style)
    elements.append(table)

    # Création et envoi du PDF
    doc.build(elements)
    buffer.seek(0)

    response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="releves_{station.nom}.pdf"'
    return response
