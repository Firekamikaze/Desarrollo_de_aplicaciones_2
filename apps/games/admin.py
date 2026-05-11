"""
Configuracion del Admin para gestionar el catalogo de juegos.
"""

from django.contrib import admin
from django.utils import timezone
from .models import Categoria, Juego


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'slug', 'creado_en')
    prepopulated_fields = {'slug': ('nombre',)}
    search_fields = ('nombre',)


@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = (
        'titulo', 'subido_por', 'categoria', 'desarrollador',
        'anio_lanzamiento', 'estado', 'visitas',
        'es_destacado', 'creado_en'
    )
    list_filter = ('estado', 'categoria', 'anio_lanzamiento', 'es_destacado')
    search_fields = ('titulo', 'descripcion', 'desarrollador', 'subido_por__username')
    list_editable = ('estado', 'es_destacado')
    date_hierarchy = 'creado_en'
    
    # slug, subido_por, revisado_por y fecha_revision son de solo lectura
    readonly_fields = (
        'slug', 'visitas', 'creado_en', 'actualizado_en',
        'subido_por', 'revisado_por', 'fecha_revision'
    )

    fieldsets = (
        ('Informacion basica', {
            'fields': ('titulo', 'slug', 'descripcion', 'categoria')
        }),
        ('Archivos', {
            'fields': ('archivo_swf', 'thumbnail')
        }),
        ('Metadatos', {
            'fields': ('desarrollador', 'anio_lanzamiento', 'subido_por')
        }),
        ('Moderacion', {
            'fields': ('estado', 'notas_moderacion', 'revisado_por', 'fecha_revision'),
            'classes': ('collapse',)
        }),
        ('Visibilidad', {
            'fields': ('es_destacado', 'visitas')
        }),
        ('Tiempos', {
            'fields': ('creado_en', 'actualizado_en'),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        # Si es un juego NUEVO, asignar automaticamente al usuario logueado
        if not change:
            obj.subido_por = request.user
        
        # Si cambio el estado y ya no esta en revision, registrar moderacion
        if 'estado' in form.changed_data and obj.estado != 'revision':
            obj.revisado_por = request.user
            obj.fecha_revision = timezone.now()
        
        super().save_model(request, obj, form, change)