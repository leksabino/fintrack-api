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
    ├── frontend/
    │   ├── index.html
    │   ├── style.css
    │   └── app.js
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

4. Para testar o frontend simples, abrir o arquivo `frontend/index.html` no navegador.

## Endpoints

| Método | Rota | O que faz |
| --- | --- | --- |
| GET | / | Verifica se a API está rodando |
| POST | /users/ | Cria usuário |
| POST | /auth/login | Faz login e devolve access e refresh |
| POST | /auth/refresh | Troca refresh por access novo |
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

## Dia 3 - Refresh token com rotação

Agora o login devolve 2 crachás:

- `access_token`: dura 30 minutos, é o que usa para criar transação
- `refresh_token`: dura 7 dias, é o que usa para pedir um access novo sem digitar senha

Como funciona:

- `create_access_token` coloca `"type": "access"`
- `create_refresh_token` coloca `"type": "refresh"`
- `get_current_user` só aceita `type` igual a `access`
- `POST /auth/refresh` recebe o `refresh_token`, valida, e devolve 2 crachás novos. Isso se chama rotação.

## Frontend simples - Como ele usa o refresh

O frontend é só para demonstrar o backend. Ele não é o produto.

Como ele funciona:

- Depois do login, guarda `access_token` e `refresh_token` no `localStorage`
- Toda chamada manda `Authorization: Bearer <access_token>`
- Se o backend devolver `401`, o frontend chama `POST /auth/refresh` sozinho, guarda os 2 novos, e tenta de novo
- Só se o refresh também vencer, depois de 7 dias, é que ele pede email e senha de novo
- O backend libera o CORS para o frontend conseguir chamar a API

Como testar:

1. Rodar `uvicorn app.main:app --reload`
2. Abrir `frontend/index.html`
3. Fazer login com o mesmo email e senha do /docs
4. Criar transação e ver na lista

## Testes

    pytest

## Variáveis de ambiente

Copie o arquivo de exemplo e ajuste se precisar:

    cp .env.example .env

## Desenvolvido por

Alexssander Sabino