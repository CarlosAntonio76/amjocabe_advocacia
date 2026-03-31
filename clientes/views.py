from django.shortcuts import render
from .models import Cliente

def lista_clientes(request):
    template_name = 'lista.html'
    clientes = Cliente.objects.all()
    return render(request, template_name, {'clientes': clientes})