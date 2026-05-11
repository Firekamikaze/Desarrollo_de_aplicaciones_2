"""
Modelo de juegos simplificado.
Categoría opcional, subido_por automático, flujo de moderación.
"""

from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class Categoria(models.Model):
    """Categoría opcional para organizar (no obligatoria)."""
    nombre = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    descripcion = models.TextField(blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'
        ordering = ['nombre']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nombre)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre


class Juego(models.Model):
    ESTADO_OPCIONES = [
        ('revision', 'En revision'),
        ('activo', 'Activo'),
        ('rechazado', 'Rechazado'),
        ('inactivo', 'Inactivo'),
    ]

    titulo = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    descripcion = models.TextField(blank=True)

    # Categoria OPCIONAL
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='juegos'
    )

    desarrollador = models.CharField(max_length=200, blank=True)
    anio_lanzamiento = models.PositiveIntegerField(null=True, blank=True)

    archivo_swf = models.FileField(upload_to='juegos/swf/%Y/%m/')
    thumbnail = models.ImageField(upload_to='juegos/thumbs/%Y/%m/', blank=True)

    estado = models.CharField(max_length=20, choices=ESTADO_OPCIONES, default='revision')
    visitas = models.PositiveIntegerField(default=0)
    es_destacado = models.BooleanField(default=False)

    # Moderación
    notas_moderacion = models.TextField(blank=True, verbose_name='Notas del moderador')
    revisado_por = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='juegos_revisados'
    )
    fecha_revision = models.DateTimeField(null=True, blank=True)

    # Auditoría
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    subido_por = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='juegos_subidos'
    )

    class Meta:
        verbose_name = 'Juego'
        verbose_name_plural = 'Juegos'
        ordering = ['-creado_en']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.titulo)
            slug = base_slug
            contador = 1
            while Juego.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{contador}"
                contador += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.titulo} ({self.get_estado_display()})"

    def incrementar_visitas(self):
        self.visitas += 1
        self.save(update_fields=['visitas'])
