# SistemaGestion/urls.py

from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),
    # CORRECCIÓN: Conecta las URLs de la aplicación con un namespace
    path('', include(('acciones.urls', 'acciones'), namespace='acciones')),
]
# Esta línea asegura que la lista se cargue correctamente
handler404 = 'django.views.defaults.page_not_found'