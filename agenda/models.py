# apps/agenda/models.py
from django.db import models
from clientes.models import Cliente

class Agendamento(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data = models.DateTimeField()
    descricao = models.TextField()