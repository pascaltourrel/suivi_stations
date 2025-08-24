# planning/views.py
from django.shortcuts import render
from .models import Agent, Planning

def liste_planning(request):
    agents = Agent.objects.all()
    plannings = Planning.objects.all()
    jours_semaine = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
    demi_journees = ['Matin', 'Après-midi']
    context = {
        'agents': agents,
        'plannings': plannings,
        'jours_semaine': jours_semaine, # Passez la liste au template
        'demi_journees': demi_journees,
    }
    return render(request, 'planning/liste.html', context)

