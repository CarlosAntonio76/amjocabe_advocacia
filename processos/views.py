from django.shortcuts import render
from .models import Processo

def lista_processos(request):


    data_inicio = request.GET.get('data_inicio')
    data_fim = request.GET.get('data_fim')

    processos_qs = Processo.objects.all()

    if data_inicio:
        processos_qs = processos_qs.filter(data_inicio__gte=data_inicio)

    if data_fim:
        processos_qs = processos_qs.filter(data_inicio__lte=data_fim)

    processos = Processo.objects.select_related('cliente')
    return render(request, 'lista.html', {'processos': processos})


