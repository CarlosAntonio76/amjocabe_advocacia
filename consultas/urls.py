from django.urls import path
from .views import nova_consulta

urlpatterns = [
    path('', nova_consulta, name='consulta'),
]