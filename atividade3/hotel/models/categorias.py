from django.db import models

class Categoria(models.Model):
    categoria = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    capacidade = models.IntegerField()

    def __str__(self):
        return self.categoria