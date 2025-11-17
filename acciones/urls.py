# acciones/urls.py

from django.urls import path
from . import views

app_name = 'acciones' 

urlpatterns = [
    path('', views.lista_acciones, name='lista_acciones'), 
    path('panel/', views.panel_principal, name='panel_principal'),
    path('nueva/', views.crear_editar_accion, name='crear_accion'),
    path('editar/<int:id>/', views.crear_editar_accion, name='editar_accion'),
    path('eliminar/<int:id>/', views.eliminar_accion, name='eliminar_accion'),
    # --- NUEVA URL PARA REPORTES ---
    path('reportes/', views.reportes_estadisticas, name='reportes'),
]