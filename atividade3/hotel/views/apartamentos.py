from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from hotel.models import Apartamento
from hotel.models import Categoria


@login_required
def listar_apartamentos(request):
    apartamentos = Apartamento.objects.all()

    return render(request, "hotel/apartamentos/listar.html", {"apartamentos": apartamentos})

@login_required
def cadastrar_apartamento(request):
    categorias = Categoria.objects.all()
    if request.method == "POST":
        numeracao = request.POST['numeracao']
        tipo = get_object_or_404(Categoria, id=request.POST['tipo'])
        
        Apartamento.objects.create(
            numeracao = numeracao,
            tipo = tipo
        )
        
        return redirect("listar_apartamentos")
    return render(request, "hotel/apartamentos/cadastrar.html", {'categorias':categorias})

@login_required
def editar_apartamento(request, id):
    apartamento = get_object_or_404(Apartamento, id=id)
    categorias = Categoria.objects.all()

    if request.method == "POST":
        numeracao = request.POST['numeracao']
        tipo = get_object_or_404(Categoria, id=request.POST['tipo'])

        apartamento.numeracao = numeracao
        apartamento.tipo = tipo
        apartamento.save()

        return redirect("listar_apartamentos")
    return render(request, "hotel/apartamentos/editar.html", 
    {
        'apartamento': apartamento, 
        'categorias':categorias
    })

@login_required
def inativar_apartamento(request, id):
    apartamento = get_object_or_404(Apartamento, id=id)
    
    apartamento.ativo = False
    apartamento.save()

    return redirect("listar_apartamentos")

@login_required
def ativar_apartamento(request, id):
    apartamento = get_object_or_404(Apartamento, id=id)
    
    apartamento.ativo = True
    apartamento.save()

    return redirect("listar_apartamentos")