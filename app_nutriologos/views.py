from django.shortcuts import render, get_object_or_404, redirect
from .models import Nutriologo, Receta
from .forms import NutriologoForm, RecetaForm

# ----------------------------
# VISTAS DE NUTRIÓLOGOS
# ----------------------------

def listar_nutriologos(request):
    nutriologos = Nutriologo.objects.all()
    return render(request, 'listar_nutriologos.html', {'nutriologos': nutriologos})

def detalle_nutriologo(request, nutriologo_id):
    nutriologo = get_object_or_404(Nutriologo, pk=nutriologo_id)
    return render(request, 'detalle_nutriologo.html', {'nutriologo': nutriologo})

def crear_nutriologo(request):
    if request.method == 'POST':
        form = NutriologoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_nutriologos:listar_nutriologos')
    else:
        form = NutriologoForm()
    return render(request, 'formulario_nutriologo.html', {'form': form, 'titulo': 'Crear Nutriólogo'})

def editar_nutriologo(request, nutriologo_id):
    nutriologo = get_object_or_404(Nutriologo, pk=nutriologo_id)
    if request.method == 'POST':
        form = NutriologoForm(request.POST, request.FILES, instance=nutriologo)
        if form.is_valid():
            form.save()
            return redirect('app_nutriologos:detalle_nutriologo', nutriologo_id=nutriologo.id)
    else:
        form = NutriologoForm(instance=nutriologo)
    return render(request, 'formulario_nutriologo.html', {'form': form, 'titulo': 'Editar Nutriólogo'})

def borrar_nutriologo(request, nutriologo_id):
    nutriologo = get_object_or_404(Nutriologo, pk=nutriologo_id)
    if request.method == 'POST':
        nutriologo.delete()
        return redirect('app_nutriologos:listar_nutriologos')
    return render(request, 'confirmar_borrar_nutriologo.html', {'nutriologo': nutriologo})


# ----------------------------
# VISTAS DE RECETAS
# ----------------------------

def crear_receta(request, nutriologo_id):
    nutriologo = get_object_or_404(Nutriologo, pk=nutriologo_id)
    if request.method == 'POST':
        form = RecetaForm(request.POST)
        if form.is_valid():
            receta = form.save(commit=False)
            receta.nutriologo = nutriologo
            receta.save()
            return redirect('app_nutriologos:detalle_nutriologo', nutriologo_id=nutriologo.id)
    else:
        form = RecetaForm()
    return render(request, 'formulario_receta.html', {
        'form': form,
        'nutriologo': nutriologo,
        'titulo': 'Añadir Receta'
    })

def editar_receta(request, nutriologo_id, receta_id):
    nutriologo = get_object_or_404(Nutriologo, pk=nutriologo_id)
    receta = get_object_or_404(Receta, pk=receta_id)
    if request.method == 'POST':
        form = RecetaForm(request.POST, instance=receta)
        if form.is_valid():
            form.save()
            return redirect('app_nutriologos:detalle_nutriologo', nutriologo_id=nutriologo.id)
    else:
        form = RecetaForm(instance=receta)
    return render(request, 'formulario_receta.html', {
        'form': form,
        'nutriologo': nutriologo,
        'titulo': 'Editar Receta'
    })

def borrar_receta(request, nutriologo_id, receta_id):
    nutriologo = get_object_or_404(Nutriologo, pk=nutriologo_id)
    receta = get_object_or_404(Receta, pk=receta_id)
    if request.method == 'POST':
        receta.delete()
        return redirect('app_nutriologos:detalle_nutriologo', nutriologo_id=nutriologo.id)
    return render(request, 'confirmar_borrar_receta.html', {
        'receta': receta,
        'nutriologo': nutriologo
    })
