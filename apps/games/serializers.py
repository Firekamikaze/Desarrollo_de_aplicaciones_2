from rest_framework import serializers
from .models import Categoria, Juego


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'slug', 'descripcion', 'creado_en']


class JuegoListSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(
        source='categoria.nombre',
        read_only=True
    )
    subido_por_username = serializers.CharField(
        source='subido_por.username',
        read_only=True
    )

    class Meta:
        model = Juego
        fields = [
            'id', 'titulo', 'slug', 'descripcion',
            'categoria', 'categoria_nombre',
            'desarrollador', 'anio_lanzamiento',
            'estado', 'visitas', 'es_destacado',
            'thumbnail', 'subido_por', 'subido_por_username',
            'creado_en', 'actualizado_en'
        ]


class JuegoDetailSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(
        source='categoria.nombre',
        read_only=True
    )
    subido_por_username = serializers.CharField(
        source='subido_por.username',
        read_only=True
    )
    revisado_por_username = serializers.CharField(
        source='revisado_por.username',
        read_only=True
    )

    class Meta:
        model = Juego
        fields = [
            'id', 'titulo', 'slug', 'descripcion',
            'categoria', 'categoria_nombre',
            'desarrollador', 'anio_lanzamiento',
            'archivo_swf', 'thumbnail',
            'estado', 'visitas', 'es_destacado',
            'notas_moderacion', 'revisado_por', 'revisado_por_username',
            'fecha_revision', 'subido_por', 'subido_por_username',
            'creado_en', 'actualizado_en'
        ]


class JuegoCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Juego
        fields = [
            'titulo', 'descripcion', 'categoria',
            'desarrollador', 'anio_lanzamiento',
            'archivo_swf', 'thumbnail'
        ]


class ModerarJuegoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Juego
        fields = ['estado', 'notas_moderacion', 'es_destacado']