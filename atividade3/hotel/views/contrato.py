from io import BytesIO
from xml.sax.saxutils import escape

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from hotel.models import Hospedagem

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle)


@login_required
def gerar_contrato_pdf(request, id):
    hospedagem = get_object_or_404(
        Hospedagem.objects.select_related(
            'apartamento',
            'apartamento__tipo'
        ).prefetch_related('pessoas'),
        id=id
    )

    buffer = BytesIO()

    documento = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm
    )

    estilos = getSampleStyleSheet()

    titulo = ParagraphStyle(
        'TituloContrato',
        parent=estilos['Title'],
        alignment=TA_CENTER,
        fontSize=16,
        spaceAfter=8
    )

    subtitulo = ParagraphStyle(
        'SubtituloContrato',
        parent=estilos['Normal'],
        alignment=TA_CENTER,
        fontSize=10,
        textColor=colors.grey,
        spaceAfter=20
    )

    secao = ParagraphStyle(
        'SecaoContrato',
        parent=estilos['Heading2'],
        fontSize=12,
        spaceBefore=14,
        spaceAfter=8
    )

    texto = ParagraphStyle(
        'TextoContrato',
        parent=estilos['Normal'],
        fontSize=10,
        leading=16
    )

    elementos = []

    # Cabeçalho
    elementos.append(
        Paragraph('CONTRATO DE HOSPEDAGEM', titulo)
    )

    elementos.append(
        Paragraph('HOTELSYSTEM', subtitulo)
    )

    elementos.append(
        Paragraph(
            f'Documento emitido em {timezone.localdate().strftime("%d/%m/%Y")}',
            texto
        )
    )

    # Dados dos hóspedes
    elementos.append(
        Paragraph('1. IDENTIFICAÇÃO DOS HÓSPEDES', secao)
    )

    dados_hospedes = []

    for pessoa in hospedagem.pessoas.all():
        dados_hospedes.append([
            Paragraph(escape(pessoa.nome), texto)
        ])

    if not dados_hospedes:
        dados_hospedes.append([
            Paragraph('Nenhum hóspede cadastrado', texto)
        ])

    tabela_hospedes = Table(
        dados_hospedes,
        colWidths=[16 * cm]
    )

    tabela_hospedes.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.5, colors.grey),
        ('INNERGRID', (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))

    elementos.append(tabela_hospedes)

    # Dados da hospedagem
    elementos.append(
        Paragraph('2. DADOS DA HOSPEDAGEM', secao)
    )

    data_final = (
        hospedagem.data_final.strftime('%d/%m/%Y')
        if hospedagem.data_final
        else 'Em andamento'
    )

    dados_hospedagem = [
        ['Apartamento', hospedagem.apartamento.numeracao],
        ['Categoria', hospedagem.apartamento.tipo.categoria],
        ['Data de início', hospedagem.data_inicio.strftime('%d/%m/%Y')],
        ['Data de encerramento', data_final],
        ['Situação', 'Ativa' if hospedagem.ativo else 'Encerrada'],
    ]

    tabela_hospedagem = Table(
        dados_hospedagem,
        colWidths=[5 * cm, 11 * cm]
    )

    tabela_hospedagem.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.whitesmoke),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.grey),
        ('INNERGRID', (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))

    elementos.append(tabela_hospedagem)

    # Valores
    elementos.append(
        Paragraph('3. VALORES DA HOSPEDAGEM', secao)
    )

    preco = hospedagem.apartamento.tipo.preco
    preco_formatado = f'R$ {preco:.2f}'.replace('.', ',')

    elementos.append(
        Paragraph(
            f'Valor da diária: <b>{preco_formatado}</b>',
            texto
        )
    )

    if hospedagem.ativo:
        elementos.append(
            Paragraph(
                'O valor total será calculado no encerramento da hospedagem.',
                texto
            )
        )
    else:
        diarias = max(
            (hospedagem.data_final - hospedagem.data_inicio).days,
            1
        )

        total = preco * diarias
        total_formatado = f'R$ {total:.2f}'.replace('.', ',')

        elementos.append(
            Paragraph(
                f'Quantidade de diárias: <b>{diarias}</b>',
                texto
            )
        )

        elementos.append(
            Paragraph(
                f'Valor total: <b>{total_formatado}</b>',
                texto
            )
        )

    # Assinaturas
    elementos.append(Spacer(1, 3 * cm))

    assinaturas = Table(
        [
            ['________________________________', '________________________________'],
            ['Responsável pelo estabelecimento', 'Hóspede responsável'],
        ],
        colWidths=[8 * cm, 8 * cm]
    )

    assinaturas.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
    ]))

    elementos.append(assinaturas)

    documento.build(elementos)

    pdf = buffer.getvalue()
    buffer.close()

    resposta = HttpResponse(
        pdf,
        content_type='application/pdf'
    )

    resposta['Content-Disposition'] = (
        f'inline; filename="contrato_hospedagem_{hospedagem.id}.pdf"'
    )

    return resposta
