from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Beneficiario, Solicitacao, HistoricoAtendimento
from .forms import BeneficiarioForm, SolicitacaoForm

@login_required
def inicio(request):
    sols = Solicitacao.objects.select_related("beneficiario").order_by("-data_solicitacao")[:5]
    return render(request, "core/inicio.html", {
        "total_beneficiarios": Beneficiario.objects.filter(status="ativo").count(),
        "pendentes": Solicitacao.objects.filter(status="pendente").count(),
        "em_atendimento": Solicitacao.objects.filter(status="em_atendimento").count(),
        "concluidas": Solicitacao.objects.filter(status="concluida").count(),
        "solicitacoes_recentes": sols,
    })

@login_required
def lista_beneficiarios(request):
    busca = request.GET.get("q", "").strip()
    if request.method == "POST":
        form = BeneficiarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Beneficiário cadastrado com sucesso!")
            return redirect("lista_beneficiarios")
    else:
        form = BeneficiarioForm()
    bens = Beneficiario.objects.filter(status="ativo")
    if busca:
        bens = bens.filter(nome__icontains=busca)
    return render(request, "core/beneficiarios.html", {"beneficiarios": bens, "busca": busca, "form": form})

@login_required
def lista_solicitacoes(request):
    st = request.GET.get("status", "")
    if request.method == "POST":
        form = SolicitacaoForm(request.POST)
        if form.is_valid():
            sol = form.save(commit=False)
            sol.usuario_responsavel = request.user
            sol.save()
            HistoricoAtendimento.objects.create(solicitacao=sol, usuario=request.user, status_novo="pendente")
            messages.success(request, f"Solicitação nº {sol.id:04d} registrada com sucesso!")
            return redirect("lista_solicitacoes")
    else:
        form = SolicitacaoForm()
    sols = Solicitacao.objects.select_related("beneficiario", "usuario_responsavel").prefetch_related("historico").order_by("-data_solicitacao")
    if st:
        sols = sols.filter(status=st)
    return render(request, "core/solicitacoes.html", {"solicitacoes": sols, "status_filtro": st, "form": form})

@login_required
def atualizar_status_solicitacao(request, pk):
    sol = get_object_or_404(Solicitacao, pk=pk)
    if request.method == "POST":
        novo = request.POST.get("status")
        if novo in dict(Solicitacao.SITUACAO_CHOICES) and novo != sol.status:
            HistoricoAtendimento.objects.create(solicitacao=sol, usuario=request.user, status_anterior=sol.status, status_novo=novo)
            sol.status = novo
            sol.save()
            messages.success(request, f"Situação da solicitação nº {sol.id:04d} atualizada!")
    return redirect("lista_solicitacoes")
