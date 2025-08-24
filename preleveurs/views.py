from django.shortcuts import render, redirect, get_object_or_404
from .models import Station, Verification
from .forms import StationForm, VerificationForm

def station_list(request):
    """Affiche la liste de toutes les stations."""
    stations = Station.objects.all()
    return render(request, 'preleveurs/station_list.html', {'stations': stations})

def station_detail(request, pk):
    """Affiche les détails d'une station et ses vérifications."""
    station = get_object_or_404(Station, pk=pk)
    verifications = station.verifications.all().order_by('-date_verification')
    
    # Récupérer la dernière vérification pour l'affichage du résumé
    derniere_verification = verifications.first()
    
    context = {
        'station': station,
        'verifications': verifications,
        'derniere_verification': derniere_verification,
    }
    
    return render(request, 'preleveurs/station_detail.html', context)


def station_create(request):
    """Crée une nouvelle station."""
    if request.method == 'POST':
        form = StationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('station_list')
    else:
        form = StationForm()
    return render(request, 'preleveurs/station_form.html', {'form': form})

def station_update(request, pk):
    """Modifie une station existante."""
    station = get_object_or_404(Station, pk=pk)
    if request.method == 'POST':
        form = StationForm(request.POST, instance=station)
        if form.is_valid():
            form.save()
            return redirect('station_detail', pk=station.pk)
    else:
        form = StationForm(instance=station)
    return render(request, 'preleveurs/station_form.html', {'form': form})

def station_delete(request, pk):
    """Supprime une station."""
    station = get_object_or_404(Station, pk=pk)
    if request.method == 'POST':
        station.delete()
        return redirect('station_list')
    return render(request, 'preleveurs/station_confirm_delete.html', {'station': station})

def verification_create(request, station_pk):
    """Crée une nouvelle vérification pour une station donnée."""
    station = get_object_or_404(Station, pk=station_pk)
    if request.method == 'POST':
        form = VerificationForm(request.POST)
        if form.is_valid():
            verification = form.save(commit=False)
            verification.station = station
            verification.save()
            return redirect('station_detail', pk=station.pk)
    else:
        form = VerificationForm()
    return render(request, 'preleveurs/verification_form.html', {'form': form, 'station': station})

def verification_detail(request, pk):
    """Affiche les détails d'une vérification spécifique."""
    verification = get_object_or_404(Verification, pk=pk)
    return render(request, 'preleveurs/verification_detail.html', {'verification': verification})

def verification_update(request, pk):
    """Modifie une vérification existante."""
    verification = get_object_or_404(Verification, pk=pk)
    if request.method == 'POST':
        form = VerificationForm(request.POST, instance=verification)
        if form.is_valid():
            form.save()
            return redirect('station_detail', pk=verification.station.pk)
    else:
        form = VerificationForm(instance=verification)
    # La ligne à modifier : ajoutez 'verification' au contexte
    return render(request, 'preleveurs/verification_form.html', {'form': form, 'verification': verification})

def verification_delete(request, pk):
    """Supprime une vérification."""
    verification = get_object_or_404(Verification, pk=pk)
    station_pk = verification.station.pk
    if request.method == 'POST':
        verification.delete()
        return redirect('station_detail', pk=station_pk)
    return render(request, 'preleveurs/verification_confirm_delete.html', {'verification': verification})



# preleveurs/views.py

from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
from .models import Verification

def verification_pdf_reportlab(request, pk):
    """Génère un PDF de la vérification avec ReportLab."""
    verification = get_object_or_404(Verification, pk=pk)

    # Création de la réponse HTTP avec l'en-tête pour le PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="verification_{verification.pk}.pdf"'

    # Création du document PDF
    doc = SimpleDocTemplate(response, pagesize=A4)
    story = []

    # Styles pour le texte et les tableaux
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='TitleStyle', fontSize=18, spaceAfter=20, alignment=1))
    styles.add(ParagraphStyle(name='HeadingStyle', fontSize=14, spaceBefore=10, spaceAfter=5))

    # Titre du document
    title_text = f"Détails de la Vérification pour la station : {verification.station.nom}"
    story.append(Paragraph(title_text, styles['TitleStyle']))
    story.append(Paragraph(f"Date de la vérification : {verification.date_verification.strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))

    # Données des calculs
    story.append(Paragraph("<b>Résultats des calculs</b>", styles['HeadingStyle']))
    calculs_data = [
        ["Répétabilité (écart-type)", f"{verification.get_ecart_type_rep():.2f} ml"],
        ["Vitesse moyenne d'aspiration", f"{verification.get_vitesse_moyenne():.2f} m/s"],
        ["Nombre théorique de prélèvements", f"{verification.get_nombre_theorique_prelevement():.2f}"],
        ["Volume théorique", f"{verification.get_volume_theorique():.2f} ml"],
        ["Écart de volume (réel vs théorique)", f"{verification.get_ecart_pourcentage():.2f} %"],
    ]
    calculs_table = Table(calculs_data, colWidths=[3*inch, 2*inch])
    calculs_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BOX', (0, 0), (-1, -1), 1, colors.black),
    ]))
    story.append(calculs_table)
    story.append(Spacer(1, 0.2 * inch))

    # Données de saisie
    story.append(Paragraph("<b>Données de saisie</b>", styles['HeadingStyle']))
    saisie_data = [
        ["Volume programmé", f"{verification.volume_programme_ml} ml"],
        ["Essai 1 (répétabilité)", f"{verification.essais1_rep_ml} ml"],
        ["Essai 2 (répétabilité)", f"{verification.essais2_rep_ml} ml"],
        ["Essai 3 (répétabilité)", f"{verification.essais3_rep_ml} ml"],
        ["Essai 1 (vitesse)", f"{verification.essais1_vitesse_s} s"],
        ["Essai 2 (vitesse)", f"{verification.essais2_vitesse_s} s"],
        ["Essai 3 (vitesse)", f"{verification.essais3_vitesse_s} s"],
        ["Fréquence d'asservissement", f"{verification.frequence_asservissement_impulsion}"],
        ["Volume mesuré (débitmètre)", f"{verification.volume_mesure_m3} m³"],
        ["Volume prélevé", f"{verification.volume_preleve_ml} ml"],
        ["Température du rejet", f"{verification.temperature_rejet_c} °C"],
        ["Température de l'enceinte", f"{verification.temperature_enceinte_c} °C"],
    ]
    saisie_table = Table(saisie_data, colWidths=[3*inch, 2*inch])
    saisie_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BOX', (0, 0), (-1, -1), 1, colors.black),
    ]))
    story.append(saisie_table)
    
    # Construction et retour du document PDF
    doc.build(story)
    return response

