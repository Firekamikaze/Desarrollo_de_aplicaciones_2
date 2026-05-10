"""
Vistas del dashboard según roles.
Cada vista está protegida por un decorador que verifica el rol del usuario.
"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from apps.accounts.decorators import (
    admin_required, gestor_required, usuario_required, 
    visitante_required, admin_o_gestor_required
)


# --------------------------------------------------------------------------
# VISTA REDIRECTORA POR ROL (después del login)
# --------------------------------------------------------------------------
@login_required
def redirect_by_role(request):
    """
    Redirige al usuario a la vista correspondiente según su rol.
    Se usa como LOGIN_REDIRECT_URL en settings.py.
    """
    if not hasattr(request.user, 'perfil'):
        return render(request, 'errors/403.html', status=403)

    rol = request.user.perfil.rol

    # Diccionario de redirección: rol -> nombre de la URL
    destinos = {
        'administrador': 'dashboard:admin_panel',
        'gestor': 'dashboard:gestor_panel',
        'usuario': 'dashboard:usuario_panel',
        'visitante': 'dashboard:visitante_panel',
    }

    return redirect(destinos.get(rol, 'dashboard:visitante_panel'))


# --------------------------------------------------------------------------
# VISTA PARA ADMINISTRADORES
# --------------------------------------------------------------------------
@login_required
@admin_required
def admin_panel(request):
    """
    Panel exclusivo para Administradores.
    Pueden gestionar usuarios, ver estadísticas globales, configurar el sistema.
    """
    contexto = {
        'titulo': 'Panel de Administración',
        'descripcion': 'Bienvenido, Administrador. Aquí tienes control total del sistema.',
        'usuarios_count': '...',  # Aquí irían consultas reales a la BD
    }
    return render(request, 'dashboard/admin_view.html', contexto)


# --------------------------------------------------------------------------
# VISTA PARA GESTORES
# --------------------------------------------------------------------------
@login_required
@gestor_required
def gestor_panel(request):
    """
    Panel para Gestores.
    Manejan operaciones del día a día: pedidos, clientes, reportes.
    """
    contexto = {
        'titulo': 'Panel de Gestor',
        'descripcion': 'Bienvenido, Gestor. Administra las operaciones aquí.',
    }
    return render(request, 'dashboard/gestor_view.html', contexto)


# --------------------------------------------------------------------------
# VISTA PARA USUARIOS ESTÁNDAR
# --------------------------------------------------------------------------
@login_required
@usuario_required
def usuario_panel(request):
    """
    Panel para Usuarios estándar.
    Acceso a sus propios datos, historial, configuraciones personales.
    """
    contexto = {
        'titulo': 'Mi Panel',
        'descripcion': f'Bienvenido, {request.user.first_name}. Este es tu espacio personal.',
    }
    return render(request, 'dashboard/usuario_view.html', contexto)


# --------------------------------------------------------------------------
# VISTA PARA VISITANTES
# --------------------------------------------------------------------------
@login_required
@visitante_required
def visitante_panel(request):
    """
    Panel para Visitantes.
    Acceso muy limitado, solo información pública o de lectura.
    """
    contexto = {
        'titulo': 'Acceso de Visitante',
        'descripcion': 'Bienvenido, Visitante. Tu acceso es de solo lectura.',
    }
    return render(request, 'dashboard/visitante_view.html', contexto)


# --------------------------------------------------------------------------
# VISTA COMPARTIDA (ADMIN + GESTOR)
# --------------------------------------------------------------------------
@login_required
@admin_o_gestor_required
def reportes_view(request):
    """
    Ejemplo de vista compartida entre roles.
    Tanto Administradores como Gestores pueden ver reportes.
    """
    contexto = {
        'titulo': 'Reportes Operativos',
        'descripcion': 'Esta vista es accesible tanto para Administradores como para Gestores.',
    }
    return render(request, 'dashboard/reportes.html', contexto)