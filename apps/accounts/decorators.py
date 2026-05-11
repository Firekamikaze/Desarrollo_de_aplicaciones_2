"""
Decoradores de permisos por rol.
"""

from django.shortcuts import render
from django.core.exceptions import PermissionDenied


def rol_requerido(rol_esperado):
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied("Debes iniciar sesión.")
            if not hasattr(request.user, 'perfil'):
                raise PermissionDenied("No tienes perfil asignado.")
            if request.user.perfil.rol != rol_esperado:
                return render(request, 'errors/403.html', status=403)
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


def admin_required(view_func):
    return rol_requerido('administrador')(view_func)


def gestor_required(view_func):
    return rol_requerido('gestor')(view_func)


def usuario_required(view_func):
    return rol_requerido('usuario')(view_func)


def admin_o_gestor_required(view_func):
    """
    Permite acceso a Administradores O Gestores.
    """
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            raise PermissionDenied("Debes iniciar sesión.")
        if not hasattr(request.user, 'perfil'):
            raise PermissionDenied("Perfil no encontrado.")
        rol = request.user.perfil.rol
        if rol not in ['administrador', 'gestor']:
            return render(request, 'errors/403.html', status=403)
        return view_func(request, *args, **kwargs)
    return _wrapped_view
