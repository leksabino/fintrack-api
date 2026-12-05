# Modelagem do Banco - Fintrack API

## Visão geral

O Fintrack tem 3 tabelas: users, categories e transactions.

- Um usuário tem várias transações.
- Uma categoria tem várias transações.
- Uma transação pertence a um usuário e a uma categoria.

## Tabela users

Guarda quem usa o sistema.

| Campo | Tipo | Regra |
| --- | --- | --- |
| id | Integer | Chave principal, único |
| name | String | Obrigatório |
| email | String | Obrigatório, único |
| hashed_password | String | Obrigatório, senha embaralhada |

## Tabela categories

Guarda as gavetas, como Alimentação, Salário, Transporte.

| Campo | Tipo | Regra |
| --- | --- | --- |
| id | Integer | Chave principal, único |
| name | String | Obrigatório, único |
| description | String | Opcional |

## Tabela transactions

Guarda as movimentações, o extrato.

| Campo | Tipo | Regra |
| --- | --- | --- |
| id | Integer | Chave principal, único |
| amount | Float | Obrigatório, maior que zero |
| type | String | Obrigatório, entrada ou saida |
| description | String | Opcional |
| date | DateTime | Automático, hora de agora |
| user_id | Integer | Obrigatório, link para users.id |
| category_id | Integer | Opcional, link para categories.id |

## Relacionamentos

- users.id -> transactions.user_id
  Um usuário pode ter várias transações. Uma transação tem um dono.

- categories.id -> transactions.category_id
  Uma categoria pode ter várias transações. Uma transação vai para uma gaveta.

## Regras de negócio

- Não deixa criar usuário com email duplicado.
- Não deixa criar transação com tipo diferente de entrada ou saida.
- Não deixa criar transação com valor zero ou negativo.
- Nunca devolve a senha na resposta.
- O token dura 30 minutos.