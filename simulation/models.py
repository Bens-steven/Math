from django.db import models  # <--- LA CORRECTION EST ICI

class RapportSimulation(models.Model):
    date_simulation = models.DateTimeField(auto_now_add=True)
    scenario = models.CharField(max_length=50)
    vehicules_total = models.IntegerField()
    attente_moyenne = models.FloatField()
    vitesse_moyenne = models.FloatField()

    def __str__(self):
        return f"Rapport {self.id} - {self.scenario} ({self.date_simulation.strftime('%d/%m %H:%M')})"