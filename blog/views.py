from django.shortcuts import render, redirect
from .models import Autor, Categoria, Post
from .forms import AutorForm, CategoriaForm, PostForm, BuscarPostForm

# Página principal
def index(request):
    return render(request, 'blog/index.html')

# Formularios de agregar
def agregar_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = AutorForm()

    return render(request, 'blog/formulario.html', {
    'form': form,
    'titulo': 'Agregar Autor'
}) 

def agregar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = CategoriaForm()
    return render(request, 'blog/agregar_categoria.html', {'form': form})

def agregar_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = PostForm()
    return render(request, 'blog/agregar_post.html', {'form': form})

# Buscar posts
def buscar_post(request):
    resultados = []
    if request.method == 'POST':
        form = BuscarPostForm(request.POST)
        if form.is_valid():
            titulo = form.cleaned_data['titulo']
            resultados = Post.objects.filter(titulo__icontains=titulo)
    else:
        form = BuscarPostForm()
    return render(request, 'blog/buscar_post.html', {'form': form, 'resultados': resultados})