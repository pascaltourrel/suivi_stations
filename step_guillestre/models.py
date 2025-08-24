# step_guillestre/models.py
from django.db import models

class StationStepGuillestre(models.Model):
    nom = models.CharField(max_length=100)
    localisation = models.CharField(max_length=200)
    debit_bachee = models.FloatField(
        verbose_name="Débit d'une bâchée (en m³)",
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.nom}"

class MesureStepGuillestre(models.Model):
    station = models.ForeignKey(StationStepGuillestre, on_delete=models.CASCADE)
    nombre_bachee_lit_1 = models.IntegerField(help_text="Nombre de bâchées lit 1", null=True, blank=True)
    nombre_bachee_lit_2 = models.IntegerField(help_text="Nombre de bâchées lit 2", null=True, blank=True)
    compteur_eau = models.FloatField(help_text="Compteur d'eau", null=True, blank=True)
    date_mesure = models.DateField()
    volume_total_lit_1 = models.FloatField(
        verbose_name="Volume total lit 1 (m³)",
        blank=True,
        null=True
    )
    volume_total_lit_2 = models.FloatField(
        verbose_name="Volume total lit 2 (m³)",
        blank=True,
        null=True
    )

    class Meta:
        unique_together = ('station', 'date_mesure')

    def __str__(self):
        return f"{self.station.nom} - {self.date_mesure}"
from django.db import models

# Nouveaux champs pour stocker les deltas
delta_nombre_bachee_lit_1 = models.IntegerField(null=True, blank=True)
delta_nombre_bachee_lit_2 = models.IntegerField(null=True, blank=True)
delta_compteur_eau = models.FloatField(null=True, blank=True)
    
def __str__(self):
        return f"Mesure du {self.date_mesure.strftime('%d/%m/%Y %H:%M')} - {self.station.nom}"

