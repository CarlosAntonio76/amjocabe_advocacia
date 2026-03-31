from django.db import models
from clientes.models import Cliente

class Processo(models.Model):
    cliente = models.ForeignKey('clientes.Cliente', on_delete=models.CASCADE)

    numero = models.CharField(max_length=50)
    area = models.CharField(max_length=100)
    descricao = models.TextField()

    status = models.CharField(max_length=20, default='andamento')
    data_inicio = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.numero



