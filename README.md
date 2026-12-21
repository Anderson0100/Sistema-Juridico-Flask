# ⚖️ Sistema Jurídico Completo – Flask + MySQL + WhatsApp

> **Projeto de portfólio legado.** Não está em produção e não deve receber dados reais de clientes. O sistema AL Jurídico AI atual é um projeto separado.

Sistema web completo para gestão de escritórios de advocacia, desenvolvido com **Python (Flask)**, banco de dados **MySQL** e integração com **WhatsApp, Google Calendar e APIs jurídicas**.

Projeto com arquitetura real de backend, pronto para uso em ambiente profissional.

---

## 🧠 Visão Geral

O sistema permite que escritórios de advocacia gerenciem:

- Clientes
- Processos
- Prazos
- Audiências
- Atendimento via WhatsApp
- Comunicação interna

Tudo em um único ambiente integrado.

---

## 🚀 Principais Funcionalidades

### 👥 Gestão de Usuários
- Login com autenticação segura
- Perfis: **Admin, Advogado e Cliente**
- Controle de permissões por tipo de usuário

---

### ⚖️ Gestão Jurídica
- Cadastro de processos
- Acompanhamento de andamento
- Controle de prazos
- Registro de movimentações
- Upload de documentos (PDF)

---

### 📅 Agenda e Organização
- Integração com **Google Calendar**
- Controle de audiências e compromissos
- Visualização centralizada de tarefas

---

### 🤖 Atendimento Inteligente (WhatsApp)
- Bot automático para atendimento inicial
- Menu interativo para clientes
- Consulta de processos via mensagem
- Encaminhamento para atendimento humano
- Sistema de fila de atendimento

---

### 📊 Dashboard
- Painel do advogado com visão geral
- Painel do cliente para acompanhamento
- Indicadores e resumo do sistema

---

## 🔗 Integrações

- 📅 Google Calendar API
- 💬 WhatsApp API (via Docker)
- ⚖️ DataJud (consulta de processos)
- 🤖 OpenAI (respostas inteligentes)

---

## 🛠️ Tecnologias Utilizadas

- Python 3
- Flask
- MySQL
- SQLAlchemy
- HTML, CSS e JavaScript
- Docker
- Postman (testes de API)
- dotenv (.env)
- Werkzeug (segurança de senhas)

---

## 📂 Estrutura do Projeto


Sistema-Juridico-Flask/
│
├── app.py
├── core/
├── routes/
├── services/
├── utils/
│
├── templates/
├── static/
├── uploads/
│
├── whatsapp/
├── whatsapp-api/


---

## 🔐 Segurança

- Senhas criptografadas (hash)
- Sessões protegidas
- Variáveis sensíveis via `.env`
- Controle de acesso por perfil

---

## ⚙️ Como Executar

### 1️⃣ Clonar o projeto

git clone https://github.com/Anderson0100/Sistema-Juridico-Flask.git

cd Sistema-Juridico-Flask


### 2️⃣ Criar ambiente virtual

python -m venv venv
venv\Scripts\activate


### 3️⃣ Instalar dependências

pip install -r requirements.txt


### 4️⃣ Configurar o ambiente de demonstração

Copie `.env.example` para `.env`, gere uma chave aleatória e insira-a em `SECRET_KEY`.
Mantenha SQLite e integrações externas desabilitadas.

```bash
python -c "import secrets; print(secrets.token_hex(32))"
flask --app app init-demo
flask --app app run --host 127.0.0.1
```

Acesse http://127.0.0.1:5000. As credenciais fictícias são geradas no terminal,
sem senhas padrão compartilhadas. O comando recusa bancos não vazios e não apaga dados.

### 5️⃣ Testes

```bash
python -m unittest discover -s tests -v
```

A suíte inclui controles de segurança e, quando as dependências estão instaladas,
testes Flask sobre SQLite temporário. O GitHub Actions não realiza deploy.

## Arquitetura

```mermaid
flowchart LR
  U[Usuários fictícios] --> W[Flask e CSRF]
  W --> A[Autenticação e autorização]
  A --> R[Rotas e regras de negócio]
  R --> D[(SQLite local)]
  R -. opcionais .-> I[Integrações externas desativadas por padrão]
```

## Segurança e limitações

- Login de cliente usa CPF e senha, não data de nascimento; contas antigas precisam redefinir a senha com `flask --app app reset-password ID`.
- Contas inativas e sessões com papel desatualizado são recusadas. O sistema ainda não possui MFA ou limitação de tentativas de login.
- A demonstração não admite reset destrutivo por HTTP. O deploy automático foi removido.
- O webhook fica fechado até a configuração de um token distinto com pelo menos 32 caracteres. Uma integração autorizada precisa enviar o cabeçalho `X-Webhook-Token` via intermediário confiável se o provedor não o suportar; não foi validado com a Evolution API real.
- A IA, o agendador e as integrações externas devem permanecer desligados no laboratório. A proteção de dados pessoais, o isolamento completo e a segurança de tokens OAuth ainda exigem revisão.
- A aplicação usa cookies seguros por padrão; `SESSION_COOKIE_SECURE=false` é somente para o servidor local HTTP de demonstração.
- O Compose exige segredos locais novos, mantém bancos na rede interna e expõe a API apenas no localhost. Copie `whatsapp-api/.env.example` e gere segredos próprios se fizer um laboratório isolado. Não reutilize valores antigos.
- Credenciais anteriormente versionadas podem permanecer no histórico Git; troque-as se chegaram a ser usadas. Nunca publique dados, tokens ou arquivos de clientes.

---

## 🎯 Objetivo do Projeto

Este sistema foi desenvolvido para:

- Demonstrar conhecimento em backend real
- Trabalhar com APIs externas
- Construir um sistema completo do zero
- Aplicar boas práticas de segurança e arquitetura

---

## 👨‍💻 Autor

**Anderson Junior**  
GitHub: https://github.com/Anderson0100