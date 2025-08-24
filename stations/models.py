from django.db import models

# stations/models.py
class Station(models.Model):
    TYPE_NAPPE = 'nappe'
    TYPE_CHOICES = [
        (TYPE_NAPPE, 'Station de mesure de nappe'),
    ]
    nom = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default=TYPE_NAPPE)
    localisation = models.CharField(max_length=200)
    seuil_alerte = models.FloatField(default=0.0, help_text="Niveau d'eau à partir duquel une alerte est déclenchée")

    def __str__(self):
        return f"{self.nom} ({self.get_type_display()})"


# stations/models.py
class MesureNappe(models.Model):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, limit_choices_to={'type': Station.TYPE_NAPPE})
    niveau_eau = models.FloatField(help_text="Niveau d'eau en mètres")
    date_mesure = models.DateField()
    photo = models.ImageField(upload_to='mesures_photos/', null=True, blank=True)

    class Meta:
        unique_together = ('station', 'date_mesure')

    def __str__(self):
        return f"{self.station.nom} - {self.date_mesure}"

