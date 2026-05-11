"""
Permisos personalizados para la API de juegos segun roles.
"""

from rest_framework import permissions


class EsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and hasattr(request.user, 'perfil')
            and request.user.perfil.es_administrador()
        )


class EsGestorOAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated or not hasattr(request.user, 'perfil'):
            return False
        return request.user.perfil.rol in ['administrador', 'gestor']


class EsOwnerOAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False
        if hasattr(request.user, 'perfil') and request.user.perfil.es_administrador():
            return True
        return obj.subido_por == request.user
