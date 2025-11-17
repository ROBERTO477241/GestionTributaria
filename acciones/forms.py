# acciones/forms.py

from django import forms
from .models import Accion

# Este formulario generará los campos de entrada de datos
class AccionForm(forms.ModelForm):
    class Meta:
        model = Accion
        fields = ['nombre', 'categoria', 'estado', 'responsable', 'fecha_inicio', 'fecha_termino', 'descripcion']
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}),
            'fecha_termino': forms.DateInput(attrs={'type': 'date'}),
        }