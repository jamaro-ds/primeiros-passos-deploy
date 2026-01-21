from django.db import models
from unidades.models import Unidade
from salas.models import Sala

class Bem(models.Model):
    nome = models.CharField("Nome", max_length=100, unique=True)
    tombo = models.CharField("Tombo", max_length=50, unique=True)
    
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE, null=True, blank=True)

    unidade = models.ForeignKey(Unidade, on_delete=models.CASCADE, null=True, blank=True)
    

    class Meta:
        verbose_name = "Bem"
        verbose_name_plural = "Bens"
        ordering = ["nome"]

    def __str__(self):
        return self.nome