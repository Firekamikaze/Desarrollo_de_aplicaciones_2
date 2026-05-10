"""
Decoradores personalizados para proteger vistas según el rol del usuario.
Un decorador es una función que envuelve una vista y decide si deja pasar 
al usuario o lo redirige/bloquea.
"""

from django.shortcuts import render
from django.core.exceptions import PermissionDenied


def rol_requerido(rol_esperado):
    """
    Fábrica de decoradores: recibe el nombre del rol y devuelve un decorador.
    
    Uso:
        @rol_requerido('administrador')
        def mi_vista(request):
            ...
    """
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            # Verifica que el usuario esté autenticado
            if not request.user.is_authenticated:
                raise PermissionDenied("Debes iniciar sesión para acceder aquí.")

            # Verifica que el usuario tenga un perfil (evita error si no existe)
            if not hasattr(request.user, 'perfil'):
                raise PermissionDenied("No tienes un perfil asignado.")

            # Compara el rol del usuario con el rol requerido
            if request.user.perfil.rol != rol_esperado:
                # Si no coincide, muestra la plantilla de error 403
                return render(request, 'errors/403.html', status=403)

            # Si todo está bien, ejecuta la vista original
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator


# Decoradores específicos listos para usar (más legibles en las vistas)
def admin_required(view_func):
    """Solo permite acceso a usuarios con rol 'administrador'."""
    return rol_requerido('administrador')(view_func)


def gestor_required(view_func):
    """Solo permite acceso a usuarios con rol 'gestor'."""
    return rol_requerido('gestor')(view_func)


def usuario_required(view_func):
    """Solo permite acceso a usuarios con rol 'usuario'."""
    return rol_requerido('usuario')(view_func)


def visitante_required(view_func):
    """Solo permite acceso a usuarios con rol 'visitante'."""
    return rol_requerido('visitante')(view_func)


def admin_o_gestor_required(view_func):
    """
    Permite acceso a administradores O gestores.
    Útil para vistas de gestión que ambos roles pueden usar.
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