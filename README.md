# 💰 API de Finanças Pessoais

API REST para controle financeiro pessoal, desenvolvida com **FastAPI** e **SQLAlchemy**. Permite cadastrar usuários, autenticar com **JWT** e organizar categorias, transações e orçamentos.

> 🚧 Projeto em desenvolvimento.

---

## 📌 Funcionalidades

- Cadastro de usuários com e-mail único
- Senhas protegidas com hash **bcrypt**
- Autenticação via **JWT** (OAuth2 Password Bearer)
- Rota protegida para consultar o usuário autenticado
- Atualização parcial de dados do usuário
- Modelagem de **categorias**, **transações** e **orçamentos** (tabelas e schemas prontos)

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|---|---|
| [Python 3.10+](https://www.python.org/) | Linguagem principal |
| [FastAPI](https://fastapi.tiangolo.com/) | Framework web |
| [SQLAlchemy](https://www.sqlalchemy.org/) | ORM |
| [Pydantic](https://docs.pydantic.dev/) | Validação de dados e schemas |
| [bcrypt](https://pypi.org/project/bcrypt/) | Hash de senhas |
| [PyJWT](https://pyjwt.readthedocs.io/) | Geração e validação de tokens |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Variáveis de ambiente |

---

## 📁 Estrutura do projeto

```
.
├── database.py              # Engine, Base e sessão do banco (get_db)
├── .env                     # Variáveis de ambiente (não versionar)
└── app/
    ├── routes/
    │   ├── auth.py          # Rotas de autenticação
    │   └── users.py         # Rotas de usuário
    ├── schemas/             # Schemas Pydantic
    │   ├── usuario.py
    │   ├── categories.py
    │   ├── transactions.py
    │   └── budgets.py
    ├── tables/              # Modelos SQLAlchemy
    │   ├── users.py
    │   ├── categories.py
    │   ├── transactions.py
    │   └── budgets.py
    └── utils/
        └── security.py      # Hash de senha, JWT e get_current_user
```

---

## 🗄️ Modelo de dados

**usuario**
| Campo | Tipo |
|---|---|
| id | Integer (PK) |
| nome | String(70) |
| email | String (único) |
| senha_hash | String |
| created_at | DateTime |

**categorias**
| Campo | Tipo |
|---|---|
| id | Integer (PK) |
| nome | String(70) |
| tipo | String |
| user_id | FK → usuario.id |
| created_at | DateTime (timezone) |

**transacoes**
| Campo | Tipo |
|---|---|
| id | Integer (PK) |
| descricao | String(70), opcional |
| valor | Numeric(12,2) |
| data | Date |
| user_id | FK → usuario.id |
| category_id | FK → categorias.id |
| created_at | DateTime (timezone) |

**orcamento**
| Campo | Tipo |
|---|---|
| id | Integer (PK) |
| nome | String(50) |
| limite | Numeric(12,2) |
| user_id | FK → usuario.id |
| category_id | FK → categorias.id |

---

## ⚙️ Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install fastapi "uvicorn[standard]" sqlalchemy pydantic "pydantic[email]" bcrypt pyjwt python-dotenv python-multipart
```

> Instale também o driver do seu banco (ex.: `psycopg2-binary` para PostgreSQL).

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
DATABASE_URL=postgresql://usuario:senha@localhost:5432/nome_do_banco
SECRET_KEY=uma_chave_secreta_bem_grande_e_aleatoria
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

| Variável | Descrição |
|---|---|
| `DATABASE_URL` | String de conexão com o banco de dados |
| `SECRET_KEY` | Chave usada para assinar os tokens JWT |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Tempo de expiração do token, em minutos |

### 5. Execute a aplicação

```bash
uvicorn main:app --reload
```

> Ajuste `main:app` para o nome do arquivo onde está a instância `FastAPI()`.

As tabelas são criadas automaticamente na inicialização (`Base.metadata.create_all`).

---

## 📖 Documentação interativa

Com a aplicação rodando, acesse:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 🔌 Endpoints

| Método | Rota | Descrição | Autenticação |
|---|---|---|---|
| `POST` | `/register` | Cadastra um novo usuário | ❌ |
| `POST` | `/login` | Autentica e retorna o token JWT | ❌ |
| `GET` | `/me` | Retorna os dados do usuário logado | ✅ |
| `PATCH` | `/users/{user_id}` | Atualiza dados de um usuário | ⚠️ em desenvolvimento |

### Exemplos

**Cadastro**

```bash
curl -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{"nome": "Maria", "email": "maria@email.com", "senha": "123456"}'
```

**Login**

```bash
curl -X POST http://localhost:8000/login \
  -d "username=maria@email.com&password=123456"
```

Resposta:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

**Rota protegida**

```bash
curl http://localhost:8000/me \
  -H "Authorization: Bearer SEU_TOKEN"
```

---

## 🔐 Segurança

- Senhas nunca são armazenadas em texto puro (hash com bcrypt e salt)
- Tokens JWT assinados com HS256 e com expiração obrigatória
- Respostas de erro `401` com o header `WWW-Authenticate: Bearer`

---

## 🗺️ Próximos passos

- [ ] Criar rotas de CRUD para categorias, transações e orçamentos
- [ ] Filtros e relatórios (gastos por categoria e por período)
- [ ] Alertas ao ultrapassar o limite do orçamento
- [ ] Migrações com Alembic
- [ ] Testes automatizados

---

## 👤 Autor

Desenvolvido por **sla-b**

[![GitHub](https://img.shields.io/badge/GitHub-seu--usuario-181717?logo=github)](https://github.com/seu-usuario)

---
