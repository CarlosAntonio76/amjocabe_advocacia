from django.shortcuts import render
from django.db.models import Count, Sum
from processos.models import Processo
from clientes.models import Cliente
from financeiro.models import Honorario
import json


def dashboard(request):
    template_name = 'dashboard.html'
    # KPIs
    total_clientes = Cliente.objects.count()
    total_processos = Processo.objects.count()

    total_recebido = Honorario.objects.filter(pago=True).aggregate(
        total=Sum('valor')
    )['total'] or 0

    # Processos por área (TOP 5)
    processos_area = (
        Processo.objects
        .values('area')
        .annotate(total=Count('id'))
        .order_by('-total')[:5]
    )

    # Processos por status
    processos_status = (
        Processo.objects
        .values('status')
        .annotate(total=Count('id'))
    )

    context = {
        'total_clientes': total_clientes,
        'total_processos': total_processos,
        'total_recebido': total_recebido,

        'labels_area': json.dumps([p['area'] for p in processos_area]),
        'data_area': json.dumps([p['total'] for p in processos_area]),

        'labels_status': json.dumps([p['status'] for p in processos_status]),
        'data_status': json.dumps([p['total'] for p in processos_status]),
    }

    return render(request, template_name, context)




