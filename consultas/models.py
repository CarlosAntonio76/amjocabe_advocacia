from django.db import models

class Consulta(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    area_sugerida = models.CharField(max_length=100, blank=True)

    # NOVO
    convertido = models.BooleanField(default=False)

    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


