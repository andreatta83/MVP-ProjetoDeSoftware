from django import forms
from .models import Beneficiario, Solicitacao


class BeneficiarioForm(forms.ModelForm):
    class Meta:
        model = Beneficiario
        fields = ['nome', 'data_nascimento', 'telefone', 'status']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'data_nascimento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'telefone': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }


class SolicitacaoForm(forms.ModelForm):
    class Meta:
        model = Solicitacao
        fields = ['beneficiario', 'descricao']
        widgets = {
            'beneficiario': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'required': True}),
        }
