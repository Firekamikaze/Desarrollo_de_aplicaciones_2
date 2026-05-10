"""
Configuración del Django Admin para gestionar usuarios y perfiles.
Aquí personalizamos cómo se ven y se editan las tablas en /admin/
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Perfil


# --------------------------------------------------------------------------
# Inline: Permite editar el Perfil DENTRO de la pantalla de edición del User
# --------------------------------------------------------------------------
class PerfilInline(admin.StackedInline):
    model = Perfil
    can_delete = False  # No permitir borrar el perfil desde el User
    verbose_name_plural = 'Perfil de usuario'
    fk_name = 'user'    # Campo de la relación


# --------------------------------------------------------------------------
# Reemplazamos el UserAdmin nativo para incluir el PerfilInline
# --------------------------------------------------------------------------
class UserAdmin(BaseUserAdmin):
    """
    Admin personalizado para el modelo User.
    Agregamos el inline de Perfil y columnas útiles en la lista.
    """
    inlines = (PerfilInline,)

    # Columnas que se muestran en la lista de usuarios (/admin/auth/user/)
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'get_rol',
        'is_staff',
        'date_joined'
    )

    # Filtros laterales para buscar por rol
    list_filter = BaseUserAdmin.list_filter + ('perfil__rol',)

    # Buscador que también busca por rol
    search_fields = BaseUserAdmin.search_fields + ('perfil__rol',)

    def get_rol(self, obj):
        """
        Método para mostrar el rol en la lista de usuarios.
        Accede al perfil relacionado y devuelve el rol legible.
        """
        return obj.perfil.get_rol_display()
    get_rol.short_description = 'Rol'  # Título de la columna
    get_rol.admin_order_field = 'perfil__rol'  # Permite ordenar por este campo


# Desregistramos el User original y registramos nuestro personalizado
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


# --------------------------------------------------------------------------
# También registramos el Perfil de forma independiente (opcional pero útil)
# --------------------------------------------------------------------------
@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    """
    Admin independiente para el modelo Perfil.
    Útil si quieres ver todos los perfiles sin entrar usuario por usuario.
    """
    list_display = ('user', 'rol', 'telefono', 'creado_en')
    list_filter = ('rol', 'creado_en')
    search_fields = ('user__username', 'user__email', 'telefono')
    list_editable = ('rol',)  # Permite cambiar el rol directamente en la lista