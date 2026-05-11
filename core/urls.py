"""
Enrutador principal del proyecto.
"""

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Flash Preservation API",
        default_version='v1',
        description="API para repositorio de preservación de juegos Flash",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contacto@flashpreservation.local"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    # Raíz: catálogo público (sin login)
    path('', lambda request: redirect('games:catalogo', permanent=False)),

    # Admin
    path('admin/', admin.site.urls),

    # Autenticación
    path('accounts/', include('apps.accounts.urls', namespace='accounts')),

    # Dashboard por roles
    path('dashboard/', include('apps.dashboard.urls', namespace='dashboard')),

    # API REST v1
    path('api/v1/', include('apps.games.urls_api', namespace='games_api')),

    # Documentación API con drf-yasg (Swagger / ReDoc)
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),

    # Templates web (catálogo, jugar, CRUD juegos)
    path('juegos/', include('apps.games.urls', namespace='games')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)