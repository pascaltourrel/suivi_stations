# relevages/models.py
from django.db import models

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
from django.db import models

# Create your models here.

# relevages/models.py
from django.db import models
from datetime import datetime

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

    def temps_marche(self, autre_mesure):
        if self.date_mesure and autre_mesure.date_mesure:
            delta = autre_mesure.date_mesure - self.date_mesure
            return delta.days * 24 + delta.seconds // 3600
        return 0

