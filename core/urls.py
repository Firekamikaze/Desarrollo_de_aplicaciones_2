"""
Enrutador principal (maestro) del proyecto.
No pongas lógica de vistas aquí; solo incluye las URLs de cada app.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Panel de administración de Django
    path('admin/', admin.site.urls),

    # Rutas de la app de autenticación (registro, login, logout)
    # namespace='accounts' permite usar {% url 'accounts:login' %} en templates
    path('accounts/', include('apps.accounts.urls', namespace='accounts')),

    # Rutas del dashboard (vistas según roles)
    path('dashboard/', include('apps.dashboard.urls', namespace='dashboard')),

    # Página de inicio pública (opcional, puedes crear una app 'home')
    # path('', include('apps.home.urls', namespace='home')),
]

# --------------------------------------------------------------------------
# En modo DEBUG, servir archivos MEDIA y STATIC con el servidor de desarrollo
# --------------------------------------------------------------------------
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)