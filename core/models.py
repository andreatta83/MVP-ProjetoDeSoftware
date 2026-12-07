from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone


class Beneficiario(models.Model):
    STATUS_CHOICES = [('ativo', 'Ativo'), ('inativo', 'Inativo')]
    nome = models.CharField(max_length=150)
    data_nascimento = models.DateField(null=True, blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ativo')

    def clean(self):
        if self.data_nascimento and self.data_nascimento > timezone.now().date():
            raise ValidationError({'data_nascimento': 'A data de nascimento não pode ser futura.'})

    def __str__(self):
        return self.nome


class Solicitacao(models.Model):
    SITUACAO_CHOICES = [
        ('pendente', 'Pendente'),
        ('em_atendimento', 'Em atendimento'),
        ('concluida', 'Concluída'),
        ('cancelada', 'Cancelada'),
    ]
    beneficiario = models.ForeignKey(Beneficiario, on_delete=models.PROTECT, related_name='solicitacoes')
    usuario_responsavel = models.ForeignKey(User, on_delete=models.PROTECT)
    descricao = models.TextField()
    data_solicitacao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=SITUACAO_CHOICES, default='pendente')

    def __str__(self):
        return f"Solicitação #{self.id} - {self.beneficiario.nome}"


class HistoricoAtendimento(models.Model):
    solicitacao = models.ForeignKey(Solicitacao, on_delete=models.CASCADE, related_name='historico')
    usuario = models.ForeignKey(User, on_delete=models.PROTECT)
    status_anterior = models.CharField(max_length=20, blank=True)
    status_novo = models.CharField(max_length=20)
    data_alteracao = models.DateTimeField(auto_now_add=True)
