# relevages/models.py
from django.db import models
from datetime import datetime

class StationRelevage(models.Model):
    nom = models.CharField(max_length=100)
    localisation = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.nom}"

class MesureRelevage(models.Model):
    station = models.ForeignKey(StationRelevage, on_delete=models.CASCADE)
    compteur_heures_pompe_1 = models.FloatField(help_text="Compteur heures pompe 1")
    compteur_heures_pompe_2 = models.FloatField(help_text="Compteur heures pompe 2", null=True, blank=True)
    compteur_heures_pompe_3 = models.FloatField(help_text="Compteur heures pompe 3", null=True, blank=True)
    conso_hc_ete = models.FloatField(help_text="Consommation HC été", null=True, blank=True)
    conso_hp_ete = models.FloatField(help_text="Consommation HP été", null=True, blank=True)
    conso_hc_hiver = models.FloatField(help_text="Consommation HC hiver", null=True, blank=True)
    conso_hp_hiver = models.FloatField(help_text="Consommation HP hiver", null=True, blank=True)
    date_mesure = models.DateField()

    class Meta:
        unique_together = ('station', 'date_mesure')

    def __str__(self):
        return f"{self.station.nom} - {self.date_mesure}"

    def get_temps_marche_pompe(self, autre_mesure, pompe_numero):
        """
        Calcule le temps de marche d'une pompe entre deux mesures.
        
        :param autre_mesure: L'autre objet MesureRelevage pour le calcul.
        :param pompe_numero: Le numéro de la pompe (1, 2, ou 3).
        :return: Le temps de marche en heures ou None si les données sont manquantes.
        """
        champs_pompes = {
            1: 'compteur_heures_pompe_1',
            2: 'compteur_heures_pompe_2',
            3: 'compteur_heures_pompe_3',
        }
        
        if self.station != autre_mesure.station:
            raise ValueError("Les mesures doivent appartenir à la même station.")
            
        champ = champs_pompes.get(pompe_numero)
        if not champ:
            return None

        valeur_actuelle = getattr(self, champ)
        valeur_precedente = getattr(autre_mesure, champ)

        if valeur_actuelle is not None and valeur_precedente is not None:
            # Assurer que les mesures sont dans le bon ordre chronologique pour le calcul
            if self.date_mesure > autre_mesure.date_mesure:
                return valeur_actuelle - valeur_precedente
            else:
                return valeur_precedente - valeur_actuelle
        return None