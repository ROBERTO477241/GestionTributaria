# acciones/models.py

from django.db import models
from django.contrib.auth.models import User # Necesario para el Responsable

# Opciones de Estado de la acción, según el PDF
ESTADO_CHOICES = (
    ('Pendiente', 'Pendiente'),
    ('En_revision', 'En revisión'),
    ('Finalizada', 'Finalizada'),
)

# El modelo de datos para una Acción Tributaria
class Accion(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre de acción") # [cite: 98]
    categoria = models.CharField(max_length=100) # [cite: 100]
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='Pendiente') # [cite: 103]
    responsable = models.ForeignKey(User, on_delete=models.SET_NULL, null=True) # Usuario responsable [cite: 104]
    fecha_inicio = models.DateField(verbose_name="Fecha de inicio") # [cite: 105]
    fecha_termino = models.DateField(null=True, blank=True, verbose_name="Fecha de término") # [cite: 133]
    descripcion = models.TextField(blank=True, verbose_name="Descripción") # [cite: 134]

    def __str__(self):
        return self.nombre