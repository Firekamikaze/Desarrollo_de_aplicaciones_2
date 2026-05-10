"""
Vistas de la app de autenticación.
Manejan el registro, login, logout y edición de perfil.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistroForm, LoginForm, PerfilForm


# --------------------------------------------------------------------------
# VISTA DE REGISTRO
# --------------------------------------------------------------------------
def registro_view(request):
    """
    Permite a nuevos usuarios crear una cuenta.
    Si el usuario ya está logueado, lo redirige al dashboard.
    """
    if request.user.is_authenticated:
        return redirect('dashboard:redirect_by_role')

    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()  # Guarda User + Perfil con rol
            login(request, user)  # Inicia sesión automáticamente
            messages.success(request, f'¡Bienvenido, {user.username}! Tu cuenta ha sido creada.')
            return redirect('dashboard:redirect_by_role')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = RegistroForm()

    return render(request, 'registration/register.html', {'form': form})


# --------------------------------------------------------------------------
# VISTA DE LOGIN
# --------------------------------------------------------------------------
def login_view(request):
    """
    Permite a usuarios existentes iniciar sesión.
    Usa nuestro LoginForm personalizado para mantener estilos consistentes.
    """
    if request.user.is_authenticated:
        return redirect('dashboard:redirect_by_role')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'¡Hola de nuevo, {user.username}!')
                return redirect('dashboard:redirect_by_role')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = LoginForm()

    return render(request, 'registration/login.html', {'form': form})


# --------------------------------------------------------------------------
# VISTA DE LOGOUT
# --------------------------------------------------------------------------
@login_required
def logout_view(request):
    """
    Cierra la sesión del usuario y lo redirige al login.
    El decorador @login_required asegura que solo usuarios logueados puedan "desloguearse".
    """
    logout(request)
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('accounts:login')


# --------------------------------------------------------------------------
# VISTA DE EDICIÓN DE PERFIL
# --------------------------------------------------------------------------
@login_required
def editar_perfil_view(request):
    """
    Permite al usuario logueado modificar sus datos personales.
    Actualiza tanto el modelo User como el modelo Perfil en un solo formulario.
    """
    user = request.user
    perfil = user.perfil  # Accede al perfil gracias a related_name='perfil'

    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if form.is_valid():
            # Actualiza datos del User
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            user.email = form.cleaned_data['email']
            user.save()

            # Actualiza datos del Perfil (el form se encarga del resto)
            form.save()
            messages.success(request, 'Tu perfil ha sido actualizado.')
            return redirect('dashboard:redirect_by_role')
    else:
        # Precarga los datos actuales del User en el formulario
        form = PerfilForm(instance=perfil, initial={
            'first_name': user.first_name,
            'last_name': user.last_name,
            'email': user.email,
        })

    return render(request, 'registration/editar_perfil.html', {'form': form})
