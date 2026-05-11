"""
Rutas de la API REST (para documentacion y futuro frontend).
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoriaViewSet, JuegoViewSet

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet)
router.register(r'juegos', JuegoViewSet)

app_name = 'games_api'

urlpatterns = [
    path('', include(router.urls)),
]
