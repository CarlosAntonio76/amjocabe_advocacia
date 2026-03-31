from django.urls import path
from .views import lista_processos

urlpatterns = [
    path('', lista_processos),
]