"""
Enrutador de la app dashboard.
"""

from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    # Redirección automática según rol (usada después del login)
    path('', views.redirect_by_role, name='redirect_by_role'),

    # Paneles específicos por rol
    path('admin/', views.admin_panel, name='admin_panel'),
    path('gestor/', views.gestor_panel, name='gestor_panel'),
    path('usuario/', views.usuario_panel, name='usuario_panel'),
    path('visitante/', views.visitante_panel, name='visitante_panel'),

    # Vistas compartidas entre roles
    path('reportes/', views.reportes_view, name='reportes'),
]