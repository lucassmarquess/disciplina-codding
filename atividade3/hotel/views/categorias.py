from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from hotel.models import Categoria

@login_required
def listar_categorias(request):
    categorias = Categoria.objects.all()

    return render(request, "hotel/categorias/listar.html", {"categorias":categorias})

@login_required
def cadastrar_categoria(request):
    if request.method == 'POST':
        categoria = request.POST['categoria']
        preco = request.POST['preco']
        capacidade = request.POST['capacidade']

        Categoria.objects.create(
            categoria = categoria,
            preco = preco,
            capacidade = capacidade
        )

        return redirect('listar_categorias')
    return render(request, 'hotel/categorias/cadastrar.html')

@login_required
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    if request.method == 'POST':
        nome = request.POST['categoria']
        preco = request.POST['preco']
        capacidade = request.POST['capacidade']

        categoria.categoria = nome
        categoria.preco = preco
        categoria.capacidade = capacidade
        categoria.save()

        return redirect('listar_categorias')
    return render(request, 'hotel/categorias/editar.html', {'categoria':categoria})

@login_required
def excluir_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id)

    categoria.delete()

    return redirect('listar_categorias')

