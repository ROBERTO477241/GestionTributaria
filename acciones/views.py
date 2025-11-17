# acciones/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from .forms import AccionForm
from .models import Accion 
from django.contrib.auth.models import User 

# Vista para el Panel Principal del Sistema
def panel_principal(request):
    total_acciones = Accion.objects.count()
    pendientes = Accion.objects.filter(estado='Pendiente').count()
    finalizadas = Accion.objects.filter(estado='Finalizada').count()
    en_proceso = Accion.objects.exclude(estado='Pendiente').exclude(estado='Finalizada').count()

    contexto = {
        'total_acciones': total_acciones,
        'acciones_pendientes': pendientes,
        'acciones_completadas': finalizadas,
        'acciones_en_proceso': en_proceso,
    }

    return render(request, 'acciones/panel_principal.html', contexto)

# Vista para la Gestión de Acciones Tributarias
def lista_acciones(request):
    todas_las_acciones = Accion.objects.all()

    contexto = {
        'acciones': todas_las_acciones
    }

    return render(request, 'acciones/lista_acciones.html', contexto)

# Vista para crear o editar una acción 
def crear_editar_accion(request, id=None):
    if id:
        accion = get_object_or_404(Accion, pk=id)
    else:
        accion = None

    form = AccionForm(request.POST or None, instance=accion)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('acciones:lista_acciones')

    contexto = {
        'form': form,
        'accion': accion
    }

    return render(request, 'acciones/formulario_accion.html', contexto)

# Vista para Eliminar
def eliminar_accion(request, id):
    accion = get_object_or_404(Accion, pk=id)
    accion.delete()
    return redirect('acciones:lista_acciones')

# --- NUEVA VISTA PARA REPORTES (PÁGINA 7) ---
def reportes_estadisticas(request):
    total_acciones = Accion.objects.count()
    pendientes = Accion.objects.filter(estado='Pendiente').count()
    finalizadas = Accion.objects.filter(estado='Finalizada').count()
    en_proceso = Accion.objects.exclude(estado='Pendiente').exclude(estado='Finalizada').count()

    # Calcular porcentajes para el gráfico (evitando división por cero)
    if total_acciones > 0:
        porc_pendientes = (pendientes / total_acciones) * 100
        porc_finalizadas = (finalizadas / total_acciones) * 100
        porc_en_proceso = (en_proceso / total_acciones) * 100
    else:
        porc_pendientes = 0
        porc_finalizadas = 0
        porc_en_proceso = 0

    contexto = {
        'total_acciones': total_acciones,
        'porc_pendientes': porc_pendientes,
        'porc_finalizadas': porc_finalizadas,
        'porc_en_proceso': porc_en_proceso,
    }

    return render(request, 'acciones/reportes.html', contexto)