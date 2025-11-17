# acciones/admin.py

from django.contrib import admin
from .models import Accion # Importamos el modelo Accion que creamos

# Clase para mejorar la visualización del modelo en el admin
class AccionAdmin(admin.ModelAdmin):
    # Esta línea define las columnas visibles en la lista
    list_display = ('nombre', 'categoria', 'estado', 'responsable', 'fecha_inicio', 'fecha_termino')
    list_filter = ('estado', 'categoria')
    search_fields = ('nombre', 'responsable__username')

# Registramos el modelo usando la nueva clase de configuración
admin.site.register(Accion, AccionAdmin)