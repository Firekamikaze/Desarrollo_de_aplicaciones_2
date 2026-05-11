"""
Formularios de juegos con UX limpia.
"""

from django import forms
from .models import Juego, Categoria


class JuegoForm(forms.ModelForm):
    """
    Formulario para subir/editar juegos.
    Categoria opcional, campos limpios.
    """
    class Meta:
        model = Juego
        fields = ['titulo', 'descripcion', 'categoria', 'desarrollador', 'anio_lanzamiento', 'archivo_swf', 'thumbnail']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del juego',
                'style': 'width: 100%; padding: 12px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: #fff; font-family: inherit; font-size: 14px;'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descripción del juego...',
                'style': 'width: 100%; padding: 12px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: #fff; font-family: inherit; font-size: 14px; resize: vertical;'
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-control',
                'style': 'width: 100%; padding: 12px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: #fff; font-family: inherit; font-size: 14px;'
            }),
            'desarrollador': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Estudio o autor',
                'style': 'width: 100%; padding: 12px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: #fff; font-family: inherit; font-size: 14px;'
            }),
            'anio_lanzamiento': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: 2009',
                'style': 'width: 100%; padding: 12px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: #fff; font-family: inherit; font-size: 14px;'
            }),
            'archivo_swf': forms.FileInput(attrs={
                'class': 'form-control',
                'style': 'width: 100%; padding: 12px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: #fff; font-family: inherit; font-size: 14px;'
            }),
            'thumbnail': forms.FileInput(attrs={
                'class': 'form-control',
                'style': 'width: 100%; padding: 12px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: #fff; font-family: inherit; font-size: 14px;'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['categoria'].required = False
        self.fields['categoria'].empty_label = "Sin categoría (opcional)"
        self.fields['thumbnail'].required = False
        self.fields['descripcion'].required = False
        self.fields['desarrollador'].required = False
        self.fields['anio_lanzamiento'].required = False
