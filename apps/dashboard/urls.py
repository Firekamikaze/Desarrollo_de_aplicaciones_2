"""
Enrutador de la app dashboard.
"""

from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.redirect_by_role, name='redirect_by_role'),
    path('admin/', views.admin_panel, name='admin_panel'),
    path('gestor/', views.gestor_panel, name='gestor_panel'),
    path('usuario/', views.usuario_panel, name='usuario_panel'),
    path('reportes/', views.reportes_view, name='reportes'),
]
