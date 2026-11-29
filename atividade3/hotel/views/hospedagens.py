
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.utils import timezone
from django.db import transaction
from hotel.models import Hospedagem, Pessoa, Apartamento
from django.contrib.auth.decorators import login_required


@login_required
def listar_hospedagens(request):
    hospedagens = Hospedagem.objects.all()

    return render(
        request,
        "hotel/hospedagens/listar.html",
        {'hospedagens': hospedagens}
    )


@login_required
def cadastrar_hospedagem(request):
    pessoas = Pessoa.objects.filter(ativo=True)
    apartamentos = Apartamento.objects.filter(
        ativo=True,
        status=False
    )

    erro = None

    if request.method == 'POST':
        apartamento_id = request.POST.get('apartamento')
        pessoas_ids = list(dict.fromkeys(
            request.POST.getlist('pessoas')
        ))

        if not apartamento_id or not pessoas_ids:
            erro = 'Selecione um apartamento e pelo menos uma pessoa.'

        else:
            apartamento = apartamentos.filter(
                id=apartamento_id
            ).first()

            pessoas_selecionadas = list(
                pessoas.filter(id__in=pessoas_ids)
            )

            if not apartamento:
                erro = 'Apartamento inválido ou indisponível.'

            elif len(pessoas_selecionadas) != len(pessoas_ids):
                erro = 'Uma ou mais pessoas selecionadas são inválidas.'

            elif len(pessoas_selecionadas) > apartamento.tipo.capacidade:
                erro = (
                    f'Esse apartamento permite no máximo '
                    f'{apartamento.tipo.capacidade} pessoas.'
                )

            else:
                with transaction.atomic():
                    hospedagem = Hospedagem.objects.create(
                        apartamento=apartamento
                    )

                    hospedagem.pessoas.set(pessoas_selecionadas)

                    apartamento.status = True
                    apartamento.save(update_fields=['status'])

                return redirect('listar_hospedagens')

    return render(
        request,
        'hotel/hospedagens/cadastrar.html',
        {
            'pessoas': pessoas,
            'apartamentos': apartamentos,
            'erro': erro
        }
    )


@login_required
def editar_hospedagem(request, id):
    hospedagem = get_object_or_404(Hospedagem, id=id)

    pessoas = Pessoa.objects.filter(ativo=True)

    apartamentos = Apartamento.objects.filter(
        ativo=True
    ).filter(
        Q(status=False) | Q(id=hospedagem.apartamento_id)
    )

    erro = None

    if request.method == 'POST':
        apartamento_id = request.POST.get('apartamento')
        pessoas_ids = list(dict.fromkeys(
            request.POST.getlist('pessoas')
        ))

        apartamento_novo = apartamentos.filter(
            id=apartamento_id
        ).first()

        pessoas_selecionadas = list(
            pessoas.filter(id__in=pessoas_ids)
        )

        if not apartamento_novo or not pessoas_ids:
            erro = 'Selecione um apartamento e pelo menos uma pessoa.'

        elif len(pessoas_selecionadas) != len(pessoas_ids):
            erro = 'Uma ou mais pessoas selecionadas são inválidas.'

        elif len(pessoas_selecionadas) > apartamento_novo.tipo.capacidade:
            erro = (
                f'Esse apartamento permite no máximo '
                f'{apartamento_novo.tipo.capacidade} pessoas.'
            )

        else:
            apartamento_antigo = hospedagem.apartamento

            with transaction.atomic():
                hospedagem.pessoas.set(pessoas_selecionadas)

                if apartamento_novo.id != apartamento_antigo.id:
                    hospedagem.apartamento = apartamento_novo
                    hospedagem.save(update_fields=['apartamento'])

                    apartamento_novo.status = True
                    apartamento_novo.save(update_fields=['status'])

                    apartamento_antigo.status = False
                    apartamento_antigo.save(update_fields=['status'])

            return redirect('listar_hospedagens')

    return render(
        request,
        'hotel/hospedagens/editar.html',
        {
            'hospedagem': hospedagem,
            'pessoas': pessoas,
            'apartamentos': apartamentos,
            'erro': erro
        }
    )


@login_required
def encerrar_hospedagem(request, id):
    hospedagem = get_object_or_404(Hospedagem, id=id)

    if not hospedagem.ativo:
        return redirect('listar_hospedagens')

    data_encerramento = timezone.localdate()

    diarias = max(
        (data_encerramento - hospedagem.data_inicio).days,
        1
    )

    total = hospedagem.apartamento.tipo.preco * diarias

    if request.method == 'POST':
        with transaction.atomic():
            hospedagem.data_final = data_encerramento
            hospedagem.ativo = False

            hospedagem.save(
                update_fields=['data_final', 'ativo']
            )

            apartamento = hospedagem.apartamento
            apartamento.status = False

            apartamento.save(update_fields=['status'])

        return redirect('listar_hospedagens')

    return render(
        request,
        'hotel/hospedagens/encerrar.html',
        {
            'hospedagem': hospedagem,
            'diarias': diarias,
            'total': total,
            'data_encerramento': data_encerramento
        }
    )
