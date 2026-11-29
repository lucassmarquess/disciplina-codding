from django.db import models
from .pessoa import Pessoa
from .apartamento import Apartamento

class Hospedagem(models.Model):
    pessoas = models.ManyToManyField(Pessoa, related_name='hospedagem')
    apartamento = models.ForeignKey(Apartamento, on_delete=models.PROTECT)
    data_inicio = models.DateField(auto_now_add=True)
    data_final = models.DateField(null=True, blank=True)
    ativo = models.BooleanField(default=True)

