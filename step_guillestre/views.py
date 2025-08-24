# step_guillestre/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import StationStepGuillestre, MesureStepGuillestre
from .forms import MesureStepGuillestreForm
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph
import io
import base64
import csv
from django.http import HttpResponse
import datetime

@login_required
def liste_stations_step_guillestre(request):
    stations = StationStepGuillestre.objects.all()
    return render(request, 'step_guillestre/liste.html', {'stations': stations})

# step_guillestre/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import StationStepGuillestre, MesureStepGuillestre
from .forms import MesureStepGuillestreForm
import matplotlib.pyplot as plt
import io
import base64
import csv
from django.http import HttpResponse

# step_guillestre/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import StationStepGuillestre, MesureStepGuillestre
from .forms import MesureStepGuillestreForm
import matplotlib.pyplot as plt
import io
import base64
import csv
from django.http import HttpResponse

@login_required
def detail_station_step_guillestre(request, station_id):
    station = StationStepGuillestre.objects.get(id=station_id)
    mesures = MesureStepGuillestre.objects.filter(station=station).order_by('date_mesure')
    
    # Préparez les données pour les calculs et l'affichage
    mesures_avec_calculs = []
    mesure_precedente = None
    
    for mesure in mesures:
        data = {
            'mesure': mesure,
            'delta_nombre_bachee_lit_1': None,
            'delta_nombre_bachee_lit_2': None,
            'delta_compteur_eau': None,
        }
        
        # Vérifiez si une mesure précédente existe pour faire les calculs
        if mesure_precedente:
            # Assurez-vous que les valeurs ne sont pas None avant la soustraction
            if mesure.nombre_bachee_lit_1 is not None and mesure_precedente.nombre_bachee_lit_1 is not None:
                data['delta_nombre_bachee_lit_1'] = mesure.nombre_bachee_lit_1 - mesure_precedente.nombre_bachee_lit_1
            
            if mesure.nombre_bachee_lit_2 is not None and mesure_precedente.nombre_bachee_lit_2 is not None:
                data['delta_nombre_bachee_lit_2'] = mesure.nombre_bachee_lit_2 - mesure_precedente.nombre_bachee_lit_2
                
            if mesure.compteur_eau is not None and mesure_precedente.compteur_eau is not None:
                data['delta_compteur_eau'] = mesure.compteur_eau - mesure_precedente.compteur_eau
        
        mesures_avec_calculs.append(data)
        mesure_precedente = mesure
        
    # --- Générer le graphique ---
    # Filtrez les mesures pour ne garder que celles qui ont des valeurs valides
    mesures_valides_lit_1 = [m for m in mesures if m.nombre_bachee_lit_1 is not None]
    mesures_valides_lit_2 = [m for m in mesures if m.nombre_bachee_lit_2 is not None]

    plt.figure(figsize=(10, 5))
    if mesures_valides_lit_1:
        plt.plot([mesure.date_mesure for mesure in mesures_valides_lit_1], [mesure.nombre_bachee_lit_1 for mesure in mesures_valides_lit_1], marker='o', label='Lit 1')
    
    if mesures_valides_lit_2:
        plt.plot([mesure.date_mesure for mesure in mesures_valides_lit_2], [mesure.nombre_bachee_lit_2 for mesure in mesures_valides_lit_2], marker='o', label='Lit 2')
    
    plt.xlabel('Date')
    plt.ylabel('Nombre de bâchées')
    plt.title(f'Nombre de bâchées pour {station.nom}')
    plt.legend()
    plt.grid(True)
    
    # Convertir le graphique en image base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image_png = buffer.getvalue()
    graph = base64.b64encode(image_png).decode('utf-8')
    buffer.close()
    
    return render(request, 'step_guillestre/detail.html', {
        'station': station, 
        'mesures_avec_calculs': mesures_avec_calculs,
        'graph': graph
    })

@login_required
def ajouter_mesure_step_guillestre(request, station_id):
    station = StationStepGuillestre.objects.get(id=station_id)
    if request.method == 'POST':
        form = MesureStepGuillestreForm(request.POST)
        if form.is_valid():
            mesure = form.save(commit=False)
            mesure.station = station
            
            derniere_mesure = MesureStepGuillestre.objects.filter(station=station).order_by('-date_mesure').first()
            
            debit_bachee = station.debit_bachee if station.debit_bachee is not None else 0.0
            
            if derniere_mesure:
                # Lit 1
                nb_lit_1 = mesure.nombre_bachee_lit_1 if mesure.nombre_bachee_lit_1 is not None else 0
                prev_nb_lit_1 = derniere_mesure.nombre_bachee_lit_1 if derniere_mesure.nombre_bachee_lit_1 is not None else 0
                delta_nb_lit_1 = nb_lit_1 - prev_nb_lit_1
                mesure.delta_nombre_bachee_lit_1 = delta_nb_lit_1
                
                # Lit 2
                nb_lit_2 = mesure.nombre_bachee_lit_2 if mesure.nombre_bachee_lit_2 is not None else 0
                prev_nb_lit_2 = derniere_mesure.nombre_bachee_lit_2 if derniere_mesure.nombre_bachee_lit_2 is not None else 0
                delta_nb_lit_2 = nb_lit_2 - prev_nb_lit_2
                mesure.delta_nombre_bachee_lit_2 = delta_nb_lit_2
                
                # Compteur d'eau
                compteur = mesure.compteur_eau if mesure.compteur_eau is not None else 0
                prev_compteur = derniere_mesure.compteur_eau if derniere_mesure.compteur_eau is not None else 0
                mesure.delta_compteur_eau = compteur - prev_compteur
                
                # Les calculs de volume doivent être faits ici, où les variables delta existent
                mesure.volume_total_lit_1 = delta_nb_lit_1 * debit_bachee
                mesure.volume_total_lit_2 = delta_nb_lit_2 * debit_bachee

            else:
                # C'est la première mesure, les deltas et les volumes sont nuls
                mesure.delta_nombre_bachee_lit_1 = 0
                mesure.delta_nombre_bachee_lit_2 = 0
                mesure.delta_compteur_eau = 0
                mesure.volume_total_lit_1 = 0
                mesure.volume_total_lit_2 = 0
                
            mesure.save()
            return redirect('detail_station_step_guillestre', station_id=station.id)
    else:
        form = MesureStepGuillestreForm()
    return render(request, 'step_guillestre/ajouter_mesure.html', {'form': form, 'station': station})

@login_required
def export_mesures_step_guillestre(request, station_id):
    station = StationStepGuillestre.objects.get(id=station_id)
    mesures = MesureStepGuillestre.objects.filter(station=station).order_by('date_mesure')

    # Créer un fichier CSV
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{station.nom}_mesures.csv"'

    writer = csv.writer(response)
    writer.writerow(['Date', 'Nombre de bâchées lit 1', 'Nombre de bâchées lit 2', "Compteur d'eau"])

    for mesure in mesures:
        writer.writerow([mesure.date_mesure, mesure.nombre_bachee_lit_1, mesure.nombre_bachee_lit_2, mesure.compteur_eau])

    return response



# Dans votre fichier views.py

@login_required
def export_pdf_reportlab_step_guillestre(request, station_id):
    station = StationStepGuillestre.objects.get(id=station_id)
    mesures = MesureStepGuillestre.objects.filter(station=station).order_by('date_mesure')
    
    # Récupérez le débit de la bâchée de la station.
    debit_bachee = station.debit_bachee if station.debit_bachee is not None else 0.0
    
    # Préparez les données pour le tableau PDF, en ajoutant les colonnes pour le volume
    data_for_table = [
        ['Date', 'Nb lit 1', 'Dif lit 1', 'Vol lit 1', 'Nb lit 2', 'Dif lit 2', 'Vol lit 2', 'Cpt d\'eau', 'Dif cpt d\'eau']
    ]
    mesure_precedente = None
    
    for mesure in mesures:
        delta_bachee_1 = 'N/A'
        delta_bachee_2 = 'N/A'
        delta_compteur = 'N/A'
        volume_bachee_1 = 'N/A'
        volume_bachee_2 = 'N/A'

        if mesure_precedente:
            # Assurez-vous que les valeurs ne sont pas None pour les calculs
            if mesure.nombre_bachee_lit_1 is not None and mesure_precedente.nombre_bachee_lit_1 is not None:
                delta_bachee_1 = mesure.nombre_bachee_lit_1 - mesure_precedente.nombre_bachee_lit_1
                volume_bachee_1 = delta_bachee_1 * debit_bachee
            
            if mesure.nombre_bachee_lit_2 is not None and mesure_precedente.nombre_bachee_lit_2 is not None:
                delta_bachee_2 = mesure.nombre_bachee_lit_2 - mesure_precedente.nombre_bachee_lit_2
                volume_bachee_2 = delta_bachee_2 * debit_bachee
                
            if mesure.compteur_eau is not None and mesure_precedente.compteur_eau is not None:
                delta_compteur = mesure.compteur_eau - mesure_precedente.compteur_eau

        row = [
            mesure.date_mesure.strftime('%d/%m/%Y %H:%M'),
            mesure.nombre_bachee_lit_1,
            delta_bachee_1,
            f"{volume_bachee_1:.2f} m³" if volume_bachee_1 != 'N/A' else 'N/A',
            mesure.nombre_bachee_lit_2,
            delta_bachee_2,
            f"{volume_bachee_2:.2f} m³" if volume_bachee_2 != 'N/A' else 'N/A',
            mesure.compteur_eau,
            delta_compteur
        ]
        data_for_table.append(row)
        mesure_precedente = mesure

    # Création du PDF
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    
    # ... (le reste du code pour le PDF, y compris le titre et la date) ...
    styles = getSampleStyleSheet()
    p.setFont('Helvetica-Bold', 16)
    p.drawString(30, height - 50, f'Rapport de mesure pour la station : {station.nom}')
    p.setFont('Helvetica', 10)
    p.drawString(30, height - 70, f'Généré le : {datetime.datetime.now().strftime("%d/%m/%Y à %H:%M")}')
    
    # Table de données
    table = Table(data_for_table)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    
    # Dessiner la table
    table.wrapOn(p, width, height)
    # Ajustez la position Y en fonction du nombre de lignes et du nombre de colonnes
    table.drawOn(p, 30, height - 120 - len(data_for_table) * 20)
    
    # Sauvegardez le PDF
    p.showPage()
    p.save()
    
    pdf_value = buffer.getvalue()
    buffer.close()
    
    response = HttpResponse(pdf_value, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{station.nom}_rapport.pdf"'
    
    return response
