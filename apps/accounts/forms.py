"""
Formularios personalizados para registro y edición de usuarios.
Django ya trae formularios de autenticación, pero aquí los extendemos
para incluir el campo de rol y datos del perfil.
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Perfil


# --------------------------------------------------------------------------
# FORMULARIO DE REGISTRO
# --------------------------------------------------------------------------
class RegistroForm(UserCreationForm):
    """
    Formulario de registro de nuevos usuarios.
    Hereda de UserCreationForm (que ya valida contraseñas y duplicados).
    Agregamos email, nombre, apellido y rol.
    """
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'correo@ejemplo.com'
        })
    )
    first_name = forms.CharField(
        label='Nombre',
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    last_name = forms.CharField(
        label='Apellido',
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    rol = forms.ChoiceField(
        label='Tipo de cuenta',
        choices=Perfil.ROL_OPCIONES,
        initial='usuario',
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        # Campos que aparecerán en el formulario (en este orden)
        fields = ['username', 'first_name', 'last_name', 'email', 'rol', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def save(self, commit=True):
        """
        Sobrescribimos save() para crear automáticamente el Perfil 
        con el rol seleccionado al momento de guardar el User.
        """
        user = super().save(commit=False)  # Crea el User pero no lo guarda aún
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']

        if commit:
            user.save()  # Guarda el User en la base de datos
            # Crea o actualiza el perfil con el rol elegido
            Perfil.objects.create(
                user=user,
                rol=self.cleaned_data['rol']
            )
        return user


# --------------------------------------------------------------------------
# FORMULARIO DE LOGIN (personalización de estilos)
# --------------------------------------------------------------------------
class LoginForm(AuthenticationForm):
    """
    Formulario de inicio de sesión.
    Hereda de AuthenticationForm y solo personaliza los widgets (apariencia).
    """
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nombre de usuario'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña'
        })
    )


# --------------------------------------------------------------------------
# FORMULARIO DE EDICIÓN DE PERFIL
# --------------------------------------------------------------------------
class PerfilForm(forms.ModelForm):
    """
    Formulario para que el usuario edite su propio perfil.
    Incluye campos del User (nombre, apellido, email) y del Perfil (teléfono, foto).
    """
    first_name = forms.CharField(label='Nombre', max_length=30)
    last_name = forms.CharField(label='Apellido', max_length=30)
    email = forms.EmailField(label='Correo electrónico')

    class Meta:
        model = Perfil
        fields = ['first_name', 'last_name', 'email', 'telefono', 'foto', 'fecha_nacimiento']
        widgets = {
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'foto': forms.FileInput(attrs={'class': 'form-control'}),
            'fecha_nacimiento': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }