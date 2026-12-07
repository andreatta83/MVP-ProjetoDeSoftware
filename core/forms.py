from django import forms
from .models import Beneficiario, Solicitacao


class BeneficiarioForm(forms.ModelForm):
    class Meta:
        model = Beneficiario
        fields = ['nome', 'data_nascimento', 'telefone', 'status']


class SolicitacaoForm(forms.ModelForm):
    class Meta:
        model = Solicitacao
        fields = ['beneficiario', 'descricao']
