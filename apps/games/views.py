"""
Vistas de games: catálogo público, CRUD usuario, moderación gestor/admin.
"""

from django.utils import timezone
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly

from apps.accounts.decorators import admin_required, admin_o_gestor_required
from .models import Categoria, Juego
from .serializers import (
    CategoriaSerializer,
    JuegoListSerializer,
    JuegoDetailSerializer,
    JuegoCreateSerializer,
    ModerarJuegoSerializer
)
from .permissions import EsAdmin, EsGestorOAdmin, EsOwnerOAdmin
from .forms import JuegoForm


# ==============================================================================
# API REST (Documentación en /api/docs/)
# ==============================================================================

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    lookup_field = 'slug'

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [EsAdmin()]
        return [AllowAny()]


class JuegoViewSet(viewsets.ModelViewSet):
    queryset = Juego.objects.filter(estado='activo')
    serializer_class = JuegoListSerializer
    lookup_field = 'slug'

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['titulo', 'descripcion', 'desarrollador']
    ordering_fields = ['visitas', 'creado_en', 'titulo', 'anio_lanzamiento']
    ordering = ['-creado_en']

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated and hasattr(user, 'perfil'):
            if user.perfil.rol in ['administrador', 'gestor']:
                return Juego.objects.all()
            return Juego.objects.filter(Q(estado='activo') | Q(subido_por=user)).distinct()
        return Juego.objects.filter(estado='activo')

    def get_serializer_class(self):
        if self.action == 'create':
            return JuegoCreateSerializer
        if self.action in ['update', 'partial_update']:
            return JuegoDetailSerializer
        if self.action == 'retrieve':
            return JuegoDetailSerializer
        return JuegoListSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticatedOrReadOnly()]
        if self.action in ['update', 'partial_update', 'destroy']:
            return [EsOwnerOAdmin()]
        return [AllowAny()]

    def perform_create(self, serializer):
        serializer.save(subido_por=self.request.user)

    @action(detail=True, methods=['post'], url_path='reproducir')
    def reproducir(self, request, slug=None):
        juego = self.get_object()
        if juego.estado != 'activo' and not request.user.is_authenticated:
            return Response({'detail': 'No autorizado'}, status=403)
        juego.incrementar_visitas()
        return Response({
            'titulo': juego.titulo,
            'swf_url': request.build_absolute_uri(juego.archivo_swf.url),
            'thumbnail': request.build_absolute_uri(juego.thumbnail.url) if juego.thumbnail else None,
        })

    @action(detail=True, methods=['patch'], url_path='moderar', permission_classes=[EsGestorOAdmin])
    def moderar(self, request, slug=None):
        juego = self.get_object()
        serializer = ModerarJuegoSerializer(juego, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save(revisado_por=request.user, fecha_revision=timezone.now())
        return Response({
            'mensaje': f'Juego "{juego.titulo}" actualizado a: {juego.get_estado_display()}',
            'notas': juego.notas_moderacion
        })

    @action(detail=False, methods=['get'], url_path='mis-juegos')
    def mis_juegos(self, request):
        if not request.user.is_authenticated:
            return Response({'detail': 'Autenticacion requerida'}, status=401)
        qs = Juego.objects.filter(subido_por=request.user).order_by('-creado_en')
        serializer = JuegoListSerializer(qs, many=True, context={'request': request})
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='pendientes', permission_classes=[EsGestorOAdmin])
    def pendientes(self, request):
        qs = Juego.objects.filter(estado='revision').order_by('-creado_en')
        serializer = JuegoListSerializer(qs, many=True, context={'request': request})
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='destacados')
    def destacados(self, request):
        qs = Juego.objects.filter(estado='activo', es_destacado=True)
        serializer = JuegoListSerializer(qs, many=True, context={'request': request})
        return Response(serializer.data)


# ==============================================================================
# TEMPLATES DJANGO (Funcionan YA sin Node)
# ==============================================================================

def catalogo_view(request):
    """PÚBLICO: Cualquiera puede ver y jugar."""
    juegos = Juego.objects.filter(estado='activo').select_related('categoria', 'subido_por')
    return render(request, 'games/catalogo.html', {'juegos': juegos})


def jugar_view(request, slug):
    """PÚBLICO: Cualquiera puede jugar juegos activos."""
    juego = get_object_or_404(Juego, slug=slug, estado='activo')
    juego.incrementar_visitas()
    return render(request, 'games/jugar.html', {
        'juego': juego,
        'swf_url': request.build_absolute_uri(juego.archivo_swf.url),
    })


@login_required
def mis_juegos_view(request):
    """Usuario ve sus juegos y el estado/notas de moderación."""
    juegos = Juego.objects.filter(subido_por=request.user).order_by('-creado_en')
    return render(request, 'games/mis_juegos.html', {'juegos': juegos})


@login_required
def subir_juego_view(request):
    """Usuario autenticado sube juego (queda en revisión)."""
    if request.method == 'POST':
        form = JuegoForm(request.POST, request.FILES)
        if form.is_valid():
            juego = form.save(commit=False)
            juego.subido_por = request.user
            juego.estado = 'revision'
            juego.save()
            messages.success(request, f'"{juego.titulo}" subido. Queda en revisión por un gestor.')
            return redirect('games:mis_juegos')
    else:
        form = JuegoForm()
    return render(request, 'games/subir_juego.html', {'form': form})


@login_required
def editar_juego_view(request, slug):
    """Usuario edita SOLO sus juegos. Admin edita cualquiera."""
    juego = get_object_or_404(Juego, slug=slug)

    # Verificar permiso: propietario o admin
    es_admin = hasattr(request.user, 'perfil') and request.user.perfil.es_administrador()
    if juego.subido_por != request.user and not es_admin:
        messages.error(request, 'No puedes editar este juego.')
        return redirect('games:mis_juegos')

    if request.method == 'POST':
        form = JuegoForm(request.POST, request.FILES, instance=juego)
        if form.is_valid():
            # Si el usuario edita, vuelve a revisión (excepto admin)
            if not es_admin:
                juego.estado = 'revision'
                juego.notas_moderacion = ''
                juego.revisado_por = None
                juego.fecha_revision = None
            form.save()
            messages.success(request, f'"{juego.titulo}" actualizado correctamente.')
            return redirect('games:mis_juegos')
    else:
        form = JuegoForm(instance=juego)

    return render(request, 'games/editar_juego.html', {
        'form': form,
        'juego': juego,
        'es_admin': es_admin
    })


@login_required
def eliminar_juego_view(request, slug):
    """Usuario elimina SOLO sus juegos. Admin elimina cualquiera."""
    juego = get_object_or_404(Juego, slug=slug)

    es_admin = hasattr(request.user, 'perfil') and request.user.perfil.es_administrador()
    if juego.subido_por != request.user and not es_admin:
        messages.error(request, 'No puedes eliminar este juego.')
        return redirect('games:mis_juegos')

    if request.method == 'POST':
        titulo = juego.titulo
        juego.delete()
        messages.success(request, f'"{titulo}" eliminado permanentemente.')
        return redirect('games:mis_juegos')

    return render(request, 'games/eliminar_juego.html', {'juego': juego})


@login_required
@admin_o_gestor_required
def pendientes_view(request):
    """Gestor/Admin ven juegos en revisión y pueden moderar."""
    if request.method == 'POST':
        juego_id = request.POST.get('juego_id')
        estado = request.POST.get('estado')
        notas = request.POST.get('notas', '')

        juego = get_object_or_404(Juego, id=juego_id)
        juego.estado = estado
        juego.notas_moderacion = notas
        juego.revisado_por = request.user
        juego.fecha_revision = timezone.now()
        juego.save()

        messages.success(request, f'"{juego.titulo}" marcado como {juego.get_estado_display()}.')
        return redirect('games:pendientes')

    juegos = Juego.objects.filter(estado='revision').select_related('categoria', 'subido_por')
    return render(request, 'games/pendientes.html', {'juegos': juegos})
