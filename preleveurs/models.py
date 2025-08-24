from django.db import models
import numpy as np

class Station(models.Model):
    NOM_STATIONS = [
        ('Entree Ceillac', 'Entrée Ceillac'),
        ('Sortie Ceillac', 'Sortie Ceillac'),
        ('Entree Molines', 'Entrée Molines'),
        ('Sortie Molines', 'Sortie Molines'),
        ('Entree CVV', 'Entrée CVV'),
        ('Sortie CVV', 'Sortie CVV'),
        ('Entree Abries', 'Entrée Abries'),
        ('Sortie Abries', 'Sortie Abries'),
    ]
    nom = models.CharField(max_length=50, choices=NOM_STATIONS, unique=True)
    longueur_tuyau_m = models.FloatField()
    diametre_tuyau_mm = models.FloatField()
    hauteur_aspiration_m = models.FloatField()

    def __str__(self):
        return self.nom

class Verification(models.Model):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='verifications')
    date_verification = models.DateTimeField(auto_now_add=True)
    
    # 2) Vérification de la répétabilité
    volume_programme_ml = models.FloatField()
    essais1_rep_ml = models.FloatField()
    essais2_rep_ml = models.FloatField()
    essais3_rep_ml = models.FloatField()

    # 3) Vérification de la vitesse d'aspiration
    essais1_vitesse_s = models.FloatField()
    essais2_vitesse_s = models.FloatField()
    essais3_vitesse_s = models.FloatField()

    # 4) Vérification de la fréquence de prélèvement
    frequence_asservissement_impulsion = models.FloatField()
    volume_mesure_m3 = models.FloatField()

    # 5) Vérification du volume prélevé
    volume_preleve_ml = models.FloatField()
    
    # 6) Températures
    temperature_rejet_c = models.FloatField()
    temperature_enceinte_c = models.FloatField()

    def get_ecart_type_rep(self):
        volumes = [self.essais1_rep_ml, self.essais2_rep_ml, self.essais3_rep_ml]
        return np.std(volumes)

    def get_repetabilite(self):
        # Par exemple, vous pouvez retourner l'écart-type en pourcentage du volume programmé
        ecart_type = self.get_ecart_type_rep()
        if self.volume_programme_ml > 0:
            return (ecart_type / self.volume_programme_ml) * 100
        return 0
    
    def get_vitesse_essais(self):
        longueur = self.station.longueur_tuyau_m
        vitesse1 = longueur / self.essais1_vitesse_s
        vitesse2 = longueur / self.essais2_vitesse_s
        vitesse3 = longueur / self.essais3_vitesse_s
        return [vitesse1, vitesse2, vitesse3]

    def get_temps_moyen(self):
        temps = [self.essais1_vitesse_s, self.essais2_vitesse_s, self.essais3_vitesse_s]
        return np.mean(temps)

    def get_vitesse_moyenne(self):
        return np.mean(self.get_vitesse_essais())
    
    def get_volume_moyen_repetabilite(self):
        volumes = [self.essais1_rep_ml, self.essais2_rep_ml, self.essais3_rep_ml]
        return np.mean(volumes)

    def get_nombre_theorique_prelevement(self):
        """Calcule le nombre théorique de prélèvements.
        Ce calcul est basé sur le volume mesuré par le débitmètre et la fréquence d'asservissement.
        """
        # Formule : (Volume mesuré en m³) * (Fréquence d'asservissement en imp/m3)
        return self.volume_mesure_m3 * self.frequence_asservissement_impulsion
    
    def get_volume_theorique(self):
        volume_moyen = self.get_volume_moyen_repetabilite()
        nombre_theorique = self.get_nombre_theorique_prelevement()
        return volume_moyen * nombre_theorique

    def get_ecart_pourcentage(self):
        volume_theorique = self.get_volume_theorique()
        if volume_theorique > 0:
            return ((self.volume_preleve_ml - volume_theorique) / volume_theorique) * 100
        return 0