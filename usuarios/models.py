from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

class Usuario(AbstractUser):
    tipo = models.CharField(max_length=20, choices=[
        ('cliente', 'Cliente'),
        ('advogado', 'Advogado'),
    ])