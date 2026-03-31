from django.shortcuts import render
from .models import Consulta
from .agente import sugerir_area

from clientes.models import Cliente
from processos.models import Processo


def nova_consulta(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        descricao = request.POST.get("descricao")

        area = sugerir_area(descricao)

        # 1. salva consulta
        consulta = Consulta.objects.create(
            nome=nome,
            descricao=descricao,
            area_sugerida=area
        )

        # 2. cria cliente automaticamente
        cliente = Cliente.objects.create(
            nome=nome
        )

        # 3. cria processo automaticamente
        Processo.objects.create(
            cliente=cliente,
            numero=f"PROC-{consulta.id}",
            area=area,
            descricao=descricao
        )

        # 4. marca como convertido
        consulta.convertido = True
        consulta.save()

        return render(request, 'consulta.html', {
            'resultado': area,
            'sucesso': True
        })

    return render(request, 'consulta.html')



