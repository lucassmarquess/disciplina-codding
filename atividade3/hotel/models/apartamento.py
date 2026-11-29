from django.db import models
from .categorias import Categoria

class Apartamento(models.Model):
    numeracao = models.CharField(max_length=10)
    tipo = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    status = models.BooleanField(default=False)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.numeracao

