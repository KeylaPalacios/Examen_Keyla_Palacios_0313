from django import forms
from .models import Nutriologo, Receta

# ----------------------------
# Formulario para Nutriólogos
# ----------------------------
class NutriologoForm(forms.ModelForm):
    class Meta:
        model = Nutriologo
        fields = ['nombre', 'apellido', 'correo', 'direccion', 'telefono', 'foto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'foto': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


# ----------------------------
# Formulario para Recetas
# ----------------------------
class RecetaForm(forms.ModelForm):
    class Meta:
        model = Receta
        fields = ['ingredientes', 'tipocomida', 'medicamento', 'duracion', 'alergias']
        widgets = {
            'ingredientes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'tipocomida': forms.TextInput(attrs={'class': 'form-control'}),
            'medicamento': forms.TextInput(attrs={'class': 'form-control'}),
            'duracion': forms.TextInput(attrs={'class': 'form-control'}),
            'alergias': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
