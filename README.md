# API de Alunos com FastAPI e PostgreSQL

API REST para cadastro e gerenciamento de alunos usando FastAPI, PostgreSQL, SQLAlchemy e Pydantic.

## Estrutura do projeto

```text
app/
├── main.py
├── database.py
├── models/
│   └── student.py
├── schemas/
│   └── student_schema.py
├── routes/
│   └── student_routes.py
├── services/
│   └── student_service.py
└── repositories/
    └── student_repository.py
```

## 1. Subir o PostgreSQL com Docker Compose

```bash
docker compose up -d
```

Configuração do banco:

- Banco: `students_db`
- Usuário: `postgres`
- Senha: `postgres`
- Porta local: `5432`

Para parar o banco:

```bash
docker compose down
```

## 2. Criar e ativar ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

Se sua distribuição Linux não tiver o comando `python`, use `python3`.

No Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

## 4. Configurar variáveis de ambiente

Crie seu arquivo `.env` a partir do exemplo:

```bash
cp .env.example .env
```

O projeto lê a conexão do banco pela variável `DATABASE_URL`. O valor do `.env.example` já aponta para o PostgreSQL do `docker-compose.yml`:

```text
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/students_db
```

Se preferir, exporte a variável antes de iniciar a API:

```bash
export DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/students_db
```

## 5. Rodar a API

```bash
uvicorn app.main:app --reload
```

A API ficará disponível em:

```text
http://localhost:8000
```

Documentação automática do FastAPI:

```text
http://localhost:8000/docs
```

Caso esteja utilizando uma máquina virtual, utilize o seguinte comando para rodar a API:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```


## Endpoints

### Criar aluno

`POST /students`

```json
{
  "name": "João Silva",
  "email": "joao@email.com",
  "ddd": "81",
  "phone": "99999-1111",
  "uf": "PE",
  "city": "Recife"
}
```

Resposta esperada: `201 Created`.

### Listar alunos

`GET /students`

Filtros opcionais:

```text
GET /students?uf=PE
GET /students?ddd=21
GET /students?city=Recife
```

Também é possível combinar filtros:

```text
GET /students?uf=PE&city=Recife&ddd=81
```

### Buscar aluno por ID

`GET /students/{student_id}`

Exemplo:

```text
GET /students/1
```

Quando o aluno não existir, a API retorna `404 Not Found`.

### Atualizar aluno

`PUT /students/{student_id}`

```json
{
  "name": "João Silva Atualizado",
  "email": "joao.atualizado@email.com",
  "ddd": "81",
  "phone": "98888-2222",
  "uf": "PE",
  "city": "Olinda"
}
```

### Deletar aluno

`DELETE /students/{student_id}`

Exemplo:

```text
DELETE /students/1
```

Resposta esperada: `204 No Content`.

## Validações implementadas

- `name` é obrigatório.
- `email` é obrigatório e único.
- `ddd` aceita exatamente 2 dígitos.
- `uf` aceita exatamente 2 caracteres.
- `uf` é padronizado em letras maiúsculas.
- Aluno inexistente retorna `404 Not Found`.
- E-mail duplicado retorna `409 Conflict`.

## Observação sobre criação da tabela

Ao iniciar a aplicação, o SQLAlchemy cria automaticamente a tabela `alunos` se ela ainda não existir. Isso é útil para estudo e ambiente de desenvolvimento.

Em produção, o ideal seria usar uma ferramenta de migrações, como Alembic.
