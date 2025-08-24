# releves_hebdomadaires/models.py
from django.db import models

class StationReleveHebdomadaire(models.Model):
    nom = models.CharField(max_length=100)
    localisation = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.nom}"

class MesureReleveHebdomadaire(models.Model):
    station = models.ForeignKey(StationReleveHebdomadaire, on_delete=models.CASCADE)
    date_mesure = models.DateField()

    # Eaux brutes
    ph_eaux_brutes = models.FloatField(help_text="PH eaux brutes")
    oxygene_eaux_brutes = models.FloatField(help_text="Oxygène eaux brutes")
    resistivite_eaux_brutes = models.FloatField(help_text="Résistivité eaux brutes")

    # Eaux traitées
    ph_eaux_traitees = models.FloatField(help_text="PH eaux traitées")
    oxygene_eaux_traitees = models.FloatField(help_text="Oxygène eaux traitées")
    resistivite_eaux_traitees = models.FloatField(help_text="Résistivité eaux traitées")
    ammonium_eaux_traitees = models.FloatField(help_text="Ammonium eaux traitées")

    # Autres mesures
    siccite = models.FloatField(help_text="Siccité", null=True, blank=True)
    siccite_bennes = models.FloatField(help_text="Siccité bennes", null=True, blank=True)
    dco = models.FloatField(help_text="DCO", null=True, blank=True)
    cpt_eau = models.FloatField(help_text="Compteur d'eau", null=True, blank=True)
    hph = models.FloatField(help_text="HPH", null=True, blank=True)
    hch = models.FloatField(help_text="HCH", null=True, blank=True)
    hpe = models.FloatField(help_text="HPE", null=True, blank=True)
    hce = models.FloatField(help_text="HCE", null=True, blank=True)

    class Meta:
        unique_together = ('station', 'date_mesure')

    def __str__(self):
        return f"{self.station.nom} - {self.date_mesure}"

