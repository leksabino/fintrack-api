# Fintrack API

API de controle financeiro, construída passo a passo como primeiro dia de desenvolvedor na fintech fictícia Lume.

O projeto permite criar usuário, fazer login com JWT, criar categorias e registrar transações de entrada e saída.

## O que faz

- Cria usuário com senha embaralhada
- Faz login e devolve token JWT
- Cria categoria
- Cria transação de entrada ou saída
- Lista transações do usuário
- Valida dados com Pydantic
- Testa a rota principal com Pytest

## Tecnologias

- Python 3.13
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- JWT com python-jose
- Bcrypt e Passlib para senha
- Pytest para testes
- Uvicorn como servidor

## Estrutura do projeto

    fintrack-api/
    ├── app/
    │   ├── main.py
    │   ├── config.py
    │   ├── database.py
    │   ├── core/
    │   │   └── security.py
    │   ├── models/
    │   │   ├── user.py
    │   │   ├── category.py
    │   │   └── transaction.py
    │   ├── schemas/
    │   │   ├── user.py
    │   │   ├── category.py
    │   │   ├── transaction.py
    │   │   └── auth.py
    │   ├── repositories/
    │   │   ├── user_repository.py
    │   │   ├── category_repository.py
    │   │   └── transaction_repository.py
    │   ├── services/
    │   │   ├── user_service.py
    │   │   ├── category_service.py
    │   │   ├── transaction_service.py
    │   │   └── auth_service.py
    │   ├── routes/
    │   │   ├── users.py
    │   │   ├── auth.py
    │   │   ├── categories.py
    │   │   └── transactions.py
    │   └── utils/
    ├── docs/
    │   └── modelagem.md
    ├── tests/
    │   └── test_main.py
    ├── .env.example
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Como rodar

1. Instalar as dependências:

    pip install -r requirements.txt

2. Rodar o servidor:

    uvicorn app.main:app --reload

3. Abrir no navegador:

    http://127.0.0.1:8000/docs

## Endpoints

| Método | Rota | O que faz |
| --- | --- | --- |
| GET | / | Verifica se a API está rodando |
| POST | /users/ | Cria usuário |
| POST | /auth/login | Faz login e devolve token |
| POST | /categories/ | Cria categoria |
| POST | /transactions/ | Cria transação |
| GET | /transactions/ | Lista transações |

## Exemplo de uso

Criar usuário:

    POST /users/
    {
      "name": "Lek",
      "email": "lek@lume.com",
      "password": "123456"
    }

Fazer login:

No /docs, clicar em Authorize lá em cima e colocar:

    username: lek@lume.com
    password: 123456

O username é o email. O /docs vai buscar o token sozinho.

Criar transação:

    POST /transactions/
    {
      "amount": 50.5,
      "type": "saida",
      "description": "Almoço",
      "category_id": 1
    }

## Dia 2 - Transações com usuário do token

Antes, as transações usavam `user_id = 1` fixo. Todo mundo via tudo.

Agora, as transações usam o token JWT:

- O login devolve um token com `sub` igual ao id do usuário
- A rota de transações usa `get_current_user`, que abre o token e descobre quem está logado
- Cada usuário só cria e só lista as transações dele
- O login aceita formulário, para o botão Authorize do /docs funcionar

Como testar no /docs:

1. Criar usuário em POST /users/
2. Clicar em Authorize lá em cima e colocar username igual ao email e password
3. Criar transação em POST /transactions/
4. Listar em GET /transactions/ e ver que só aparece a do usuário logado

## Testes

    pytest

## Variáveis de ambiente

Copie o arquivo de exemplo e ajuste se precisar:

    cp .env.example .env

## Desenvolvido por

Alexssander Sabino