from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Beneficiario, Solicitacao, HistoricoAtendimento


@login_required
def lista_beneficiarios(request):
    busca = request.GET.get('q', '').strip()
    beneficiarios = Beneficiario.objects.filter(status='ativo')
    if busca:
        beneficiarios = beneficiarios.filter(nome__icontains=busca)
    return render(request, 'core/beneficiarios.html', {'beneficiarios': beneficiarios, 'busca': busca})


@login_required
def lista_solicitacoes(request):
    status_filtro = request.GET.get('status', '')
    solicitacoes = Solicitacao.objects.select_related('beneficiario', 'usuario_responsavel').all()
    if status_filtro:
        solicitacoes = solicitacoes.filter(status=status_filtro)
    return render(request, 'core/solicitacoes.html', {'solicitacoes': solicitacoes, 'status_filtro': status_filtro})


@login_required
def atualizar_status_solicitacao(request, pk):
    solicitacao = get_object_or_404(Solicitacao, pk=pk)
    if request.method == 'POST':
        novo_status = request.POST.get('status')
        status_validos = dict(Solicitacao.SITUACAO_CHOICES).keys()
        if novo_status in status_validos and novo_status != solicitacao.status:
            HistoricoAtendimento.objects.create(
                solicitacao=solicitacao,
                usuario=request.user,
                status_anterior=solicitacao.status,
                status_novo=novo_status,
            )
            solicitacao.status = novo_status
            solicitacao.save()
            messages.success(request, 'Situação da solicitação atualizada com sucesso.')
    return redirect('lista_solicitacoes')
