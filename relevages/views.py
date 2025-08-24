from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import StationRelevage, MesureRelevage
from .forms import MesureRelevageForm
import matplotlib.pyplot as plt
import io
import base64
import csv
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle


@login_required
def accueil(request):
    return render(request, 'accueil.html')

@login_required
def liste_stations_relevage(request):
    stations = StationRelevage.objects.all()
    return render(request, 'relevages/liste.html', {'stations': stations})



# relevages/views.py
@login_required
def detail_station_relevage(request, station_id):
    station = StationRelevage.objects.get(id=station_id)
    mesures = MesureRelevage.objects.filter(station=station).order_by('date_mesure')

    # Liste pour stocker les résultats des calculs
    calculs_temps_marche = []

    # Boucle à partir de la deuxième mesure
    for i in range(1, len(mesures)):
        mesure_actuelle = mesures[i]
        mesure_precedente = mesures[i-1]

        # On appelle la méthode du modèle et on stocke les résultats
        calculs_temps_marche.append({
            'date_debut': mesure_precedente.date_mesure,
            'date_fin': mesure_actuelle.date_mesure,
            'pompe1': mesure_actuelle.get_temps_marche_pompe(mesure_precedente, 1),
            'pompe2': mesure_actuelle.get_temps_marche_pompe(mesure_precedente, 2),
            'pompe3': mesure_actuelle.get_temps_marche_pompe(mesure_precedente, 3),
        })
    
    # Générer le graphique
    plt.figure(figsize=(10, 5))
    plt.plot([mesure.date_mesure for mesure in mesures], [mesure.compteur_heures_pompe_1 for mesure in mesures], marker='o', label='Pompe 1')
    if mesures.exists() and mesures[0].compteur_heures_pompe_2 is not None:
        plt.plot([mesure.date_mesure for mesure in mesures], [mesure.compteur_heures_pompe_2 for mesure in mesures], marker='o', label='Pompe 2')
    if mesures.exists() and mesures[0].compteur_heures_pompe_3 is not None:
        plt.plot([mesure.date_mesure for mesure in mesures], [mesure.compteur_heures_pompe_3 for mesure in mesures], marker='o', label='Pompe 3')
    plt.xlabel('Date')
    plt.ylabel('Compteur heures')
    plt.title(f'Compteur heures pour {station.nom}')
    plt.legend()
    plt.grid(True)
    
    # Convertir le graphique en image base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    graph = base64.b64encode(image_png).decode('utf-8')
    buffer.close()
    plt.close() # Important : fermer la figure pour éviter les fuites de mémoire
    
    context = {
        'station': station,
        'mesures': mesures,
        'calculs_temps_marche': calculs_temps_marche, # On passe la nouvelle liste
        'graph': graph,
    }
    
    return render(request, 'relevages/detail.html', context)


@login_required
def ajouter_mesure_relevage(request, station_id):
    station = StationRelevage.objects.get(id=station_id)
    if request.method == 'POST':
        form = MesureRelevageForm(request.POST)
        if form.is_valid():
            mesure = form.save(commit=False)
            mesure.station = station
            mesure.save()
            return redirect('detail_station_relevage', station_id=station.id)
    else:
        form = MesureRelevageForm()
    return render(request, 'relevages/ajouter_mesure.html', {'form': form, 'station': station})


@login_required
def export_mesures_relevage(request, station_id):
    station = StationRelevage.objects.get(id=station_id)
    mesures = MesureRelevage.objects.filter(station=station).order_by('date_mesure')
    
    # Créer un fichier CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{station.nom}_mesures.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Date', 'Compteur heures pompe 1', 'Compteur heures pompe 2', 'Compteur heures pompe 3', 'Conso HC été', 'Conso HP été', 'Conso HC hiver', 'Conso HP hiver'])
    
    for mesure in mesures:
        writer.writerow([mesure.date_mesure, mesure.compteur_heures_pompe_1, mesure.compteur_heures_pompe_2, mesure.compteur_heures_pompe_3, mesure.conso_hc_ete, mesure.conso_hp_ete, mesure.conso_hc_hiver, mesure.conso_hp_hiver])
    
    return response


@login_required
def export_calculs_pdf(request, station_id):
    station = StationRelevage.objects.get(id=station_id)
    mesures = MesureRelevage.objects.filter(station=station).order_by('date_mesure')
    
    # Créer un fichier PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{station.nom}_calculs.pdf"'
    
    p = canvas.Canvas(response, pagesize=letter)
    p.setFont("Helvetica", 12)
    p.drawString(100, 750, f"Calculs pour {station.nom}")
    
    # Préparer les données pour le tableau
    data = [
        ["Date", "Cpt h. P1", "TM P1", "Cpt h. P2", "TM P2", "Cpt h. P3", "TM P3",
         "Conso HC été", "Conso HP été", "Conso HC hiver", "Conso HP hiver"]
    ]
    
    for i in range(len(mesures)):
        row = [
            mesures[i].date_mesure,
            mesures[i].compteur_heures_pompe_1,
            "",
            mesures[i].compteur_heures_pompe_2,
            "",
            mesures[i].compteur_heures_pompe_3,
            "",
            mesures[i].conso_hc_ete,
            mesures[i].conso_hp_ete,
            mesures[i].conso_hc_hiver,
            mesures[i].conso_hp_hiver
        ]
        
        if i > 0:
            tm1 = mesures[i].get_temps_marche_pompe(mesures[i-1], 1)
            tm2 = mesures[i].get_temps_marche_pompe(mesures[i-1], 2)
            tm3 = mesures[i].get_temps_marche_pompe(mesures[i-1], 3)
            row[2] = f"{tm1:.2f}" if tm1 is not None else "N/A"
            row[4] = f"{tm2:.2f}" if tm2 is not None else "N/A"
            row[6] = f"{tm3:.2f}" if tm3 is not None else "N/A"
        
        data.append(row)
    
    # Ajustement de la largeur des colonnes pour un meilleur affichage
    col_widths = [70, 45, 40, 45, 40, 35, 35, 58, 58, 58, 58]
    
    table = Table(data, colWidths=col_widths)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#ADD8E6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 6),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('INNERGRID', (0, 0), (-1, -1), 0.25, colors.lightgrey),
    ]))
    
    table_width, table_height = table.wrapOn(p, 0, 0)
    x = (letter[0] - table_width) / 2
    y = 700 - table_height
    
    table.drawOn(p, x, y)
    
    p.showPage()
    p.save()
    
    return response