from django.shortcuts import render
from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.utils.dateparse import parse_date
import json
from datetime import timedelta
from processos.models import Processo
from clientes.models import Cliente
from financeiro.models import Honorario


def dashboard(request):
    template_name = 'dashboard.html'

    # =========================
    # 📅 CAPTURA FILTROS
    # =========================
    data_inicio = request.GET.get('data_inicio')
    data_fim = request.GET.get('data_fim')

    if data_inicio:
        data_inicio = parse_date(data_inicio)

    if data_fim:
        data_fim = parse_date(data_fim)



    # =========================
    # 💰 FINANCEIRO
    # =========================
    financeiro_qs = Honorario.objects.filter(pago=True)

    if data_inicio:
        financeiro_qs = financeiro_qs.filter(data__gte=data_inicio)

    if data_fim:
        financeiro_qs = financeiro_qs.filter(data__lte=data_fim)

    financeiro_mensal = (
        financeiro_qs
        .annotate(mes=TruncMonth('data'))
        .values('mes')
        .annotate(total=Sum('valor'))
        .order_by('mes')
    )

    labels_financeiro = [
        item['mes'].strftime('%m/%Y') for item in financeiro_mensal if item['mes']
    ]

    data_financeiro = [
        float(item['total']) for item in financeiro_mensal
    ]

# novo tambem 11/04 #
# =========================
# 🏆 RANKING DE CLIENTES
# =========================

    ranking_clientes = (
        financeiro_qs
        .values('processo__cliente__nome')
        .annotate(total=Sum('valor'))
        .order_by('-total')[:5]
    )
    labels_clientes = [r['processo__cliente__nome'] for r in ranking_clientes]
    data_clientes = [float(r['total']) for r in ranking_clientes]

    # novo 11/04/2026 
    # =========================
    # 📊 COMPARATIVO (ATUAL VS ANTERIOR)
    # =========================

    labels_comparativo = []
    data_atual = []
    data_anterior = []

    if data_inicio and data_fim:

        dias = (data_fim - data_inicio).days

        data_inicio_anterior = data_inicio - timedelta(days=dias + 1)
        data_fim_anterior = data_inicio - timedelta(days=1)

        # ATUAL
        atual = (
            financeiro_qs
            .annotate(mes=TruncMonth('data'))
            .values('mes')
            .annotate(total=Sum('valor'))
            .order_by('mes')
        )

        # ANTERIOR
        anterior = (
            Honorario.objects.filter(
                pago=True,
                data__gte=data_inicio_anterior,
                data__lte=data_fim_anterior
            )
            .annotate(mes=TruncMonth('data'))
            .values('mes')
            .annotate(total=Sum('valor'))
            .order_by('mes')
        )

        # MAPA
        mapa_atual = {
            item['mes'].strftime('%m/%Y'): float(item['total'])
            for item in atual if item['mes']
        }

        mapa_anterior = {
            item['mes'].strftime('%m/%Y'): float(item['total'])
            for item in anterior if item['mes']
        }

        # UNION DE LABELS
        labels = sorted(set(mapa_atual.keys()) | set(mapa_anterior.keys()))

        labels_comparativo = labels
        data_atual = [mapa_atual.get(l, 0) for l in labels]
        data_anterior = [mapa_anterior.get(l, 0) for l in labels]

# Fim novo 11/04/2026 grafico comparativo #

# novo 
# =========================
# 📊 KPI COMPARAÇÃO
# =========================

    total_atual = financeiro_qs.aggregate(total=Sum('valor'))['total'] or 0

    total_anterior = 0
    crescimento = 0

    if data_inicio and data_fim:
        dias = (data_fim - data_inicio).days

        data_inicio_anterior = data_inicio - timedelta(days=dias + 1)
        data_fim_anterior = data_inicio - timedelta(days=1)

        financeiro_anterior = Honorario.objects.filter(
            pago=True,
            data__gte=data_inicio_anterior,
            data__lte=data_fim_anterior
        )

        total_anterior = financeiro_anterior.aggregate(total=Sum('valor'))['total'] or 0

        if total_anterior > 0:
            crescimento = ((total_atual - total_anterior) / total_anterior) * 100

# Fim novo

    # =========================
    # ⚖️ PROCESSOS
    # =========================
    processos_qs = Processo.objects.all()

    if data_inicio:
        processos_qs = processos_qs.filter(data_inicio__gte=data_inicio)

    if data_fim:
        processos_qs = processos_qs.filter(data_inicio__lte=data_fim)

    total_processos = processos_qs.count()

    processos_area = (
        processos_qs
        .values('area')
        .annotate(total=Count('id'))
        .order_by('-total')[:5]
    )

    labels_area = [p['area'] for p in processos_area]
    data_area = [p['total'] for p in processos_area]

    processos_status = (
        processos_qs
        .values('status')
        .annotate(total=Count('id'))
    )

    labels_status = [p['status'] for p in processos_status]
    data_status = [p['total'] for p in processos_status]


    # =========================
    # 👤 CLIENTES
    # =========================
    total_clientes = Cliente.objects.count()

    # =========================
    # 💵 TOTAL RECEBIDO
    # =========================
    total_recebido = financeiro_qs.aggregate(
        total=Sum('valor')
    )['total'] or 0

    # =========================
    # 📦 CONTEXTO FINAL
    # =========================
    context = {
        'total_clientes': total_clientes,
        'total_processos': total_processos,
        'total_recebido': total_recebido,

        'labels_area': json.dumps(labels_area),
        'data_area': json.dumps(data_area),

        'labels_status': json.dumps(labels_status),
        'data_status': json.dumps(data_status),

        'labels_financeiro': json.dumps(labels_financeiro),
        'data_financeiro': json.dumps(data_financeiro),
        'crescimento': round(crescimento, 2),

        'labels_comparativo': json.dumps(labels_comparativo),
        'data_atual': json.dumps(data_atual),
        'data_anterior': json.dumps(data_anterior),

        'labels_clientes': json.dumps(labels_clientes),
        'data_clientes': json.dumps(data_clientes),

    }
   

    return render(request, template_name, context)

