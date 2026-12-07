from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta
from .models import Beneficiario, Solicitacao, HistoricoAtendimento
from .forms import BeneficiarioForm, SolicitacaoForm


class FluxoAtendimentoTestCase(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(username='colaborador.demo', password='SenhaForte@2026')
        self.beneficiario = Beneficiario.objects.create(nome='João Exemplo', telefone='(41) 99999-0000')

    def test_modelo_beneficiario_data_futura_invalida(self):
        amanha = timezone.now().date() + timedelta(days=1)
        b = Beneficiario(nome='Teste Futuro', data_nascimento=amanha)
        with self.assertRaises(ValidationError):
            b.clean()

    def test_forms_validacao_campos_obrigatorios(self):
        form_b = BeneficiarioForm(data={'nome': 'Maria Exemplo', 'status': 'ativo'})
        self.assertTrue(form_b.is_valid())
        form_s = SolicitacaoForm(data={'beneficiario': self.beneficiario.id, 'descricao': 'Apoio administrativo'})
        self.assertTrue(form_s.is_valid())

    def test_criacao_solicitacao_inicia_pendente(self):
        solicitacao = Solicitacao.objects.create(
            beneficiario=self.beneficiario,
            usuario_responsavel=self.usuario,
            descricao='Solicitação de orientação sobre atendimento disponível'
        )
        self.assertEqual(solicitacao.status, 'pendente')
        self.assertIn('João Exemplo', str(solicitacao))

    def test_bloqueio_acesso_nao_autenticado(self):
        response = self.client.get(reverse('lista_solicitacoes'))
        self.assertEqual(response.status_code, 302)

    def test_consulta_beneficiarios_e_solicitacoes_autenticado(self):
        self.client.login(username='colaborador.demo', password='SenhaForte@2026')
        Solicitacao.objects.create(
            beneficiario=self.beneficiario,
            usuario_responsavel=self.usuario,
            descricao='Orientação inicial'
        )
        resp_b = self.client.get(reverse('lista_beneficiarios'), {'q': 'João'})
        self.assertEqual(resp_b.status_code, 200)
        resp_s = self.client.get(reverse('lista_solicitacoes'), {'status': 'pendente'})
        self.assertEqual(resp_s.status_code, 200)

    def test_atualizacao_status_gera_historico(self):
        self.client.login(username='colaborador.demo', password='SenhaForte@2026')
        sol = Solicitacao.objects.create(
            beneficiario=self.beneficiario,
            usuario_responsavel=self.usuario,
            descricao='Acompanhamento de demanda'
        )
        self.client.post(reverse('atualizar_status_solicitacao', args=[sol.id]), {'status': 'em_atendimento'})
        sol.refresh_from_db()
        self.assertEqual(sol.status, 'em_atendimento')
        self.assertEqual(HistoricoAtendimento.objects.filter(solicitacao=sol).count(), 1)
