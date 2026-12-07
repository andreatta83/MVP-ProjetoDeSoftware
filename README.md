# MVP-ProjetoDeSoftware
# Sistema de Gerenciamento de Beneficiários e Solicitações de Atendimento — ADCR (MVP)

## 📋 Sobre o Projeto
Este repositório contém o código-fonte do **Produto Mínimo Viável (MVP)** desenvolvido para a **Associação de Apoio para Pessoas com Doenças Crônicas e Raras (ADCR)**, localizada em Curitiba/PR. 

O sistema soluciona a fragmentação de dados e o retrabalho administrativo causados pelo uso de planilhas e registros manuais dispersos, centralizando o cadastro de beneficiários, o registro de demandas e o acompanhamento rastreável dos atendimentos (alinhado ao **ODS 3 — Saúde e Bem-Estar**).

## 🚀 Funcionalidades Principais (Escopo do MVP)
- **RF01 — Autenticação e Controle de Acesso:** Login seguro para gestores, colaboradores e voluntários autorizados.
- **RF02 & RF03 — Gestão de Beneficiários:** Cadastro, atualização e consulta rápida por nome (com controle de status ativo/inativo).
- **RF04 — Registro de Solicitações:** Abertura de demandas vinculadas a beneficiários cadastrados, com situação inicial *Pendente*.
- **RF05 & RF06 — Acompanhamento e Histórico:** Atualização de status (*Pendente*, *Em atendimento*, *Concluída*, *Cancelada*) com registro automático de auditoria (data, responsável e alteração).
- **RF07 — Filtros de Consulta:** Filtragem de solicitações por situação para agilizar a identificação de pendências.

## 🏗️ Arquitetura e Tecnologias
O projeto adota uma arquitetura monolítica baseada no padrão **MVT (Model-View-Template)** com foco em simplicidade, acessibilidade (WCAG / contraste 4.5:1) e segurança (diretrizes OWASP):
- **Linguagem:** Python 3.12
- **Framework Web:** Django 5.2 LTS (ORM, Forms/ModelForms, Authentication com PBKDF2-SHA256, TestCase)
- **Front-end:** HTML5, CSS3, Django Templates e Bootstrap 5.3 (interface responsiva)
- **Banco de Dados:** PostgreSQL 14+

## 📁 Estrutura do Projeto
```text
adcr-gestao-atendimentos-mvp/
├── config/                  # Configurações principais do projeto Django (settings, urls, wsgi)
├── core/                    # Aplicação principal (models, views, forms, urls, tests)
│   ├── migrations/          # Migrações do banco de dados relacional
│   ├── templates/core/      # Templates HTML responsivos e acessíveis
│   └── tests/               # Testes automatizados (Django TestCase)
├── static/                  # Arquivos estáticos (CSS customizado, ícones, logos)
├── .env.example             # Modelo de variáveis de ambiente (SECRET_KEY, DB_URL, etc.)
├── .gitignore               # Arquivos ignorados pelo Git (venv, .env, __pycache__)
├── manage.py                # Utilitário de linha de comando do Django
├── requirements.txt         # Dependências do projeto com versões fixadas
└── README.md                # Documentação do repositório
