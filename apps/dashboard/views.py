"""
Vistas del dashboard segun roles.
Cada vista esta protegida por un decorador que verifica el rol del usuario.
"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Sum
from apps.accounts.decorators import (
    admin_required, gestor_required, usuario_required,
    admin_o_gestor_required
)
from apps.games.models import Juego

@login_required
def redirect_by_role(request):
    """
    Redirige al usuario a la vista correspondiente segun su rol.
    """
    if not hasattr(request.user, 'perfil'):
        return render(request, 'errors/403.html', status=403)

    rol = request.user.perfil.rol

    destinos = {
        'administrador': 'dashboard:admin_panel',
        'gestor': 'dashboard:gestor_panel',
        'usuario': 'dashboard:usuario_panel',
    }

    return redirect(destinos.get(rol, 'games:catalogo'))


@login_required
@admin_required
def admin_panel(request):
    """
    Panel exclusivo para Administradores.
    """
    return render(request, 'dashboard/admin_view.html', {
        'titulo': 'Panel de Administracion',
        'descripcion': 'Bienvenido, Administrador. Aqui tienes control total del sistema.',
    })


@login_required
@gestor_required
def gestor_panel(request):
    """
    Panel para Gestores.
    """
    return render(request, 'dashboard/gestor_view.html', {
        'titulo': 'Panel de Gestor',
        'descripcion': 'Bienvenido, Gestor. Administra las operaciones aqui.',
    })


@login_required
@usuario_required
def usuario_panel(request):
    """
    Panel para Usuarios estandar.
    """
    return render(request, 'dashboard/usuario_view.html', {
        'titulo': 'Mi Panel',
        'descripcion': f'Bienvenido, {request.user.first_name}. Este es tu espacio personal.',
    })


@login_required
@admin_o_gestor_required
def reportes_view(request):
    """
    Vista compartida entre Administradores y Gestores.
    Muestra métricas reales del sistema.
    """
    total_juegos = Juego.objects.count()
    juegos_activos = Juego.objects.filter(estado='activo').count()
    juegos_revision = Juego.objects.filter(estado='revision').count()
    total_usuarios = User.objects.count()

    visitas_agg = Juego.objects.aggregate(total=Sum('visitas'))
    visitas_totales = visitas_agg['total'] or 0

    return render(request, 'dashboard/reportes.html', {
        'titulo': 'Reportes Operativos',
        'descripcion': 'Esta vista es accesible tanto para Administradores como para Gestores.',
        'total_juegos': total_juegos,
        'juegos_activos': juegos_activos,
        'juegos_revision': juegos_revision,
        'total_usuarios': total_usuarios,
        'visitas_totales': visitas_totales,
    })