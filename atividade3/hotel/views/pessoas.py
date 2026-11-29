from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from hotel.models import Pessoa
from django.contrib.auth.decorators import login_required

# Crie suas views aqui.

@login_required
def listar_pessoas(request):
    pessoas = Pessoa.objects.all()

    return render(request, "hotel/pessoas/listar.html", {'pessoas': pessoas})

@login_required
def cadastrar_pessoa(request):
    if request.method == 'POST':
        nome = request.POST['nome']
        cpf = request.POST['cpf']
        contato = request.POST['contato']

        Pessoa.objects.create(
            nome = nome,
            cpf = cpf,
            contato = contato
        )
        
        return redirect("listar_pessoas")
    return render(request, "hotel/pessoas/cadastrar.html")

@login_required
def editar_pessoa(request, id):
    pessoa = get_object_or_404(Pessoa, id=id)
    if request.method == 'POST':
        nome = request.POST['nome']
        cpf = request.POST['cpf']
        contato = request.POST['contato']

        pessoa.nome = nome
        pessoa.cpf = cpf
        pessoa.contato = contato
        pessoa.save()

        return redirect("listar_pessoas")
    return render(request, "hotel/pessoas/editar.html", {"pessoa": pessoa})

@login_required
def inativar_pessoa(request, id):
    pessoa = get_object_or_404(Pessoa, id=id)
    
    pessoa.ativo = False
    pessoa.save()

    return redirect("listar_pessoas")

@login_required
def ativar_pessoa(request, id):
    pessoa = get_object_or_404(Pessoa, id=id)
    
    pessoa.ativo = True
    pessoa.save()

    return redirect("listar_pessoas")