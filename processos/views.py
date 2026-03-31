from django.shortcuts import render
from .models import Processo

def lista_processos(request):
    processos = Processo.objects.select_related('cliente')
    return render(request, 'lista.html', {'processos': processos})