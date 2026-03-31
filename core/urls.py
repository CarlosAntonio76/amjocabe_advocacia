from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('institucional.urls')),
    path('consulta/', include('consultas.urls')),
    path('clientes/', include('clientes.urls')),
    path('processos/', include('processos.urls')),
    path('dashboard/', include('dashboard.urls')),
]

