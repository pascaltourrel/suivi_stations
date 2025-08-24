# planning/models.py
from django.db import models

class Agent(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.prenom} {self.nom}"



class Planning(models.Model):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE)
    jour = models.CharField(max_length=20, choices=[
        ('Lundi', 'Lundi'),
        ('Mardi', 'Mardi'),
        ('Mercredi', 'Mercredi'),
        ('Jeudi', 'Jeudi'),
        ('Vendredi', 'Vendredi'),
        ('Samedi', 'Samedi'),
        ('Dimanche', 'Dimanche'),
    ])
    demi_journee = models.CharField(max_length=20, choices=[
        ('Matin', 'Matin'),
        ('Après-midi', 'Après-midi'),
    ])
    activite = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.agent} - {self.jour} - {self.demi_journee} - {self.activite}"