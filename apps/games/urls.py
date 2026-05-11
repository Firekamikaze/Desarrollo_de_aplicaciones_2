"""
Rutas de templates web para juegos.
"""

from django.urls import path
from . import views

app_name = 'games'

urlpatterns = [
    # Público
    path('', views.catalogo_view, name='catalogo'),
    path('<slug:slug>/', views.jugar_view, name='jugar'),

    # Usuario (CRUD propio)
    path('usuario/mis-juegos/', views.mis_juegos_view, name='mis_juegos'),
    path('usuario/subir/', views.subir_juego_view, name='subir_juego'),
    path('usuario/editar/<slug:slug>/', views.editar_juego_view, name='editar_juego'),
    path('usuario/eliminar/<slug:slug>/', views.eliminar_juego_view, name='eliminar_juego'),

    # Gestor/Admin
    path('moderacion/pendientes/', views.pendientes_view, name='pendientes'),
]
