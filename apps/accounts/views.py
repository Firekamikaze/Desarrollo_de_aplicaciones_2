"""
Vistas de autenticación con UX mejorada.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistroForm, LoginForm, PerfilForm


def registro_view(request):
    """
    Registro de nuevos usuarios.
    """
    if request.user.is_authenticated:
        return redirect('dashboard:redirect_by_role')

    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'¡Bienvenido, {user.username}! Tu cuenta ha sido creada.')
            return redirect('dashboard:redirect_by_role')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = RegistroForm()

    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    """
    Login con reintentos ilimitados.
    Muestra errores específicos sin bloquear el formulario.
    """
    if request.user.is_authenticated:
        return redirect('dashboard:redirect_by_role')

    form = LoginForm(request, data=request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'¡Hola de nuevo, {user.username}!')
                return redirect('dashboard:redirect_by_role')
        # Si falla, el form ya tiene los errores adjuntos
        # No redirigimos, recargamos la misma página con errores visibles

    return render(request, 'registration/login.html', {'form': form})


@login_required
def logout_view(request):
    """
    Cierra sesión y redirige al catálogo público.
    """
    logout(request)
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('games:catalogo')


@login_required
def editar_perfil_view(request):
    """
    Edición de perfil limpia: nombre, apellido, email, teléfono.
    """
    user = request.user
    perfil = user.perfil

    if request.method == 'POST':
        form = PerfilForm(request.POST, instance=perfil)
        if form.is_valid():
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            user.email = form.cleaned_data['email']
            user.save()
            form.save()
            messages.success(request, 'Tu perfil ha sido actualizado.')
            return redirect('dashboard:redirect_by_role')
    else:
        form = PerfilForm(instance=perfil, initial={
            'first_name': user.first_name,
            'last_name': user.last_name,
            'email': user.email,
        })

    return render(request, 'registration/editar_perfil.html', {'form': form})
