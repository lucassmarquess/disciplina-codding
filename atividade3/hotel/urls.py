from django.urls import path
from hotel.views.pessoas import listar_pessoas, cadastrar_pessoa, editar_pessoa, inativar_pessoa, ativar_pessoa
from hotel.views.apartamentos import listar_apartamentos, cadastrar_apartamento, editar_apartamento, inativar_apartamento, ativar_apartamento
from hotel.views.hospedagens import listar_hospedagens, cadastrar_hospedagem, editar_hospedagem, encerrar_hospedagem
from hotel.views.categorias import listar_categorias, cadastrar_categoria, editar_categoria, excluir_categoria
from hotel.views.contrato import gerar_contrato_pdf

urlpatterns = [
    #pessoas
        path('pessoas/', listar_pessoas, name='listar_pessoas'),
        path('pessoas/cadastrar', cadastrar_pessoa, name='cadastrar_pessoa'),
        path('pessoas/<int:id>/editar', editar_pessoa, name='editar_pessoa'),
        path('pessoas/<int:id>/inativar', inativar_pessoa, name='inativar_pessoa'),
        path('pessoas/<int:id>/ativar', ativar_pessoa, name='ativar_pessoa'),
    #apartamentos
        path('apartamentos/', listar_apartamentos, name='listar_apartamentos'),
        path('apartamentos/cadastrar', cadastrar_apartamento, name='cadastrar_apartamento'),
        path('apartamentos/<int:id>/editar', editar_apartamento, name='editar_apartamento'),
        path('apartamentos/<int:id>/inativar', inativar_apartamento, name='inativar_apartamento'),
        path('apartamento/<int:id>/ativar', ativar_apartamento, name='ativar_apartamento'),
    #hospedagens
        path('hospedagens/', listar_hospedagens, name= 'listar_hospedagens'),
        path('hospedagens/cadastrar', cadastrar_hospedagem, name='cadastrar_hospedagem'),
        path('hospedagens/<int:id>/editar', editar_hospedagem, name='editar_hospedagem'),
        path('hospedagens/encerrar/<int:id>/', encerrar_hospedagem, name='encerrar_hospedagem'),
    #categorias
        path('categorias/', listar_categorias, name='listar_categorias'),
        path('categorias/cadastrar', cadastrar_categoria, name='cadastrar_categoria'),
        path('categorias/<int:id>/editar', editar_categoria, name='editar_categoria'),
        path('categorias/<int:id>/excluir', excluir_categoria, name='excluir_categoria'),
    #contrato
        path('hospedagens/<int:id>/contrato/', gerar_contrato_pdf, name='gerar_contrato_pdf'),
    ]
