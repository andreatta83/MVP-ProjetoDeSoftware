from django.test import TestCase
from django.contrib.auth.models import User
from .models import Beneficiario, Solicitacao, HistoricoAtendimento


class FluxoAtendimentoTestCase(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(username='colaborador.demo', password='SenhaForte@2026')
        self.beneficiario = Beneficiario.objects.create(nome='João Exemplo', telefone='(41) 99999-0000')

    def test_criacao_solicitacao_inicia_pendente(self):
        solicitacao = Solicitacao.objects.create(
            beneficiario=self.beneficiario,
            usuario_responsavel=self.usuario,
            descricao='Solicitação de orientação sobre atendimento disponível'
        )
        self.assertEqual(solicitacao.status, 'pendente')

    def test_bloqueio_acesso_nao_autenticado(self):
        response = self.client.get('/solicitacoes/')
        self.assertEqual(response.status_code, 302)
