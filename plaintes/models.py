from django.db import models

class Plainte(models.Model):
    TYPES = [
        ('equipment', 'Equipment'),
        ('hygiene', 'Hygiene'),
        ('voisinage', 'Neighborhood'),
        ('autre', 'Other'),
    ]

    nom_etudiant = models.CharField(max_length=100)
    chambre = models.CharField(max_length=10)
    numero_cite = models.CharField(max_length=100)
    types = models.CharField(max_length=50)
    description = models.TextField()
    password = models.CharField(max_length=100)
    traitee = models.BooleanField(default=False)
    date_soumission = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[
        ('Reçue', 'received'),
        ('En cours', 'in progress'),
        ('Résolue', 'resolved'),
        ('Rejetée', 'rejected'),
    ], default='Reçue')

    def __str__(self):
        return f"{self.nom_etudiant} - {self.type_plainte} -{self.status}"



class Admin(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.prenom} {self.nom}"
