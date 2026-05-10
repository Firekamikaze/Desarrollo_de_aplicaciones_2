"""
Modelos de la app de autenticación.
Extiende el User de Django para agregar roles y perfiles sin reemplazar 
el sistema de autenticación nativo (más seguro y compatible).
"""

from django.contrib.auth.models import User
from django.db import models


class Perfil(models.Model):
    """
    Perfil extendido del usuario. Se crea automáticamente cuando se registra.
    Relación 1 a 1 con User: un usuario tiene exactamente un perfil.
    """

    # Opciones de roles disponibles en todo el sistema
    ROL_OPCIONES = [
        ('administrador', 'Administrador'),  # Control total
        ('gestor', 'Gestor'),                # Gestión operativa
        ('usuario', 'Usuario'),              # Usuario estándar
        ('visitante', 'Visitante'),          # Solo lectura / acceso limitado
    ]

    # Relación uno a uno con el usuario de Django
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,  # Si se borra el User, se borra el Perfil
        related_name='perfil'      # Permite acceder como: user.perfil.rol
    )

    # Campo de rol con valor por defecto "visitante" (el más restrictivo)
    rol = models.CharField(
        max_length=20,
        choices=ROL_OPCIONES,
        default='visitante',
        verbose_name='Rol del usuario'
    )

    # Campos adicionales del perfil (puedes agregar más según necesites)
    telefono = models.CharField(max_length=20, blank=True, verbose_name='Teléfono')
    foto = models.ImageField(upload_to='perfiles/', blank=True, verbose_name='Foto de perfil')
    fecha_nacimiento = models.DateField(null=True, blank=True, verbose_name='Fecha de nacimiento')
    creado_en = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')

    class Meta:
        verbose_name = 'Perfil'
        verbose_name_plural = 'Perfiles'
        ordering = ['-creado_en']

    def __str__(self):
        # Muestra: "juanperez (Administrador)"
        return f"{self.user.username} ({self.get_rol_display()})"

    def es_administrador(self):
        """Helper rápido para verificar si es administrador."""
        return self.rol == 'administrador'

    def es_gestor(self):
        """Helper rápido para verificar si es gestor."""
        return self.rol == 'gestor'

    def es_usuario(self):
        """Helper rápido para verificar si es usuario estándar."""
        return self.rol == 'usuario'

    def es_visitante(self):
        """Helper rápido para verificar si es visitante."""
        return self.rol == 'visitante'