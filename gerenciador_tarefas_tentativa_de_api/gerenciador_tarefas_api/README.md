# Gerenciador de Tarefas API

API RESTful para gerenciamento de tarefas construída com **Django 5** e **Django REST Framework**. -- Klayton Anacleto - 01812049 -- 

---

## Tecnologias

- Python 3.11+
- Django 5.1
- Django REST Framework 3.15
- django-filter 24.3
- SQLite (desenvolvimento)

---

## Como rodar localmente

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/gerenciador_tarefas_api.git
cd gerenciador_tarefas_api

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Aplique as migrations
python manage.py migrate

# 5. Crie o superusuário (para acessar o Admin)
python manage.py createsuperuser

# 6. Suba o servidor
python manage.py runserver
```

Acesse:

| URL | Descrição |
|-----|-----------|
| http://127.0.0.1:8000/api/ | Raiz da API (DRF browsable) |
| http://127.0.0.1:8000/admin/ | Painel administrativo |

---

## Endpoints

### Categorias — `/api/categorias/`

| Método | URL | Descrição |
|--------|-----|-----------|
| GET | `/api/categorias/` | Lista todas as categorias |
| POST | `/api/categorias/` | Cria uma categoria |
| GET | `/api/categorias/{id}/` | Detalha uma categoria |
| PUT | `/api/categorias/{id}/` | Atualiza uma categoria (completo) |
| PATCH | `/api/categorias/{id}/` | Atualiza parcialmente |
| DELETE | `/api/categorias/{id}/` | Remove uma categoria |

### Tarefas — `/api/tarefas/`

| Método | URL | Descrição |
|--------|-----|-----------|
| GET | `/api/tarefas/` | Lista todas as tarefas |
| POST | `/api/tarefas/` | Cria uma tarefa |
| GET | `/api/tarefas/{id}/` | Detalha uma tarefa |
| PUT | `/api/tarefas/{id}/` | Atualiza uma tarefa (completo) |
| PATCH | `/api/tarefas/{id}/` | Atualiza parcialmente |
| DELETE | `/api/tarefas/{id}/` | Remove uma tarefa |
| POST | `/api/tarefas/{id}/concluir/` | Marca como concluída |
| GET | `/api/tarefas/atrasadas/` | Tarefas em aberto há mais de 7 dias |

### Filtros e busca

```
# Filtrar por prioridade
GET /api/tarefas/?prioridade=HIGH

# Filtrar por status
GET /api/tarefas/?concluida=false

# Filtrar por categoria
GET /api/tarefas/?categoria=1

# Busca por texto no título ou descrição
GET /api/tarefas/?search=django

# Ordenar por data de criação (mais antigas primeiro)
GET /api/tarefas/?ordering=criada_em

# Combinar filtros
GET /api/tarefas/?prioridade=HIGH&concluida=false&ordering=-criada_em
```

---

## Exemplos de payload JSON

### Criar categoria

```json
POST /api/categorias/
Content-Type: application/json

{
  "nome": "Estudos"
}
```

**Resposta 201 Created:**
```json
{
  "id": 1,
  "nome": "Estudos"
}
```

---

### Criar tarefa

```json
POST /api/tarefas/
Content-Type: application/json

{
  "titulo": "Estudar Django REST Framework",
  "descricao": "Revisar ViewSets, Routers e Serializers",
  "prioridade": "HIGH",
  "concluida": false,
  "categoria": 1
}
```

**Resposta 201 Created:**
```json
{
  "id": 1,
  "titulo": "Estudar Django REST Framework",
  "descricao": "Revisar ViewSets, Routers e Serializers",
  "prioridade": "HIGH",
  "concluida": false,
  "categoria": 1,
  "categoria_nome": "Estudos",
  "criada_em": "2026-05-15T10:00:00.000000-03:00",
  "atualizada_em": "2026-05-15T10:00:00.000000-03:00"
}
```

---

### Atualização parcial (PATCH)

```json
PATCH /api/tarefas/1/
Content-Type: application/json

{
  "concluida": true
}
```

**Resposta 200 OK:** objeto completo atualizado.

---

### Marcar como concluída

```json
POST /api/tarefas/1/concluir/
```

**Resposta 200 OK:**
```json
{
  "status": "tarefa concluída com sucesso",
  "id": 1
}
```

---

### Tarefas atrasadas

```
GET /api/tarefas/atrasadas/
```

**Resposta 200 OK:**
```json
{
  "total": 2,
  "tarefas": [
    {
      "id": 3,
      "titulo": "Tarefa esquecida",
      ...
    }
  ]
}
```

---

## Códigos de status

| Código | Significado |
|--------|-------------|
| 200 OK | GET, PUT, PATCH, ação customizada bem-sucedidos |
| 201 Created | POST criou um novo recurso |
| 204 No Content | DELETE bem-sucedido (body vazio) |
| 400 Bad Request | Body inválido ou validação falhou |
| 404 Not Found | Recurso não existe |
| 500 Server Error | Erro interno no servidor |

---

## Regras de negócio

- **Título mínimo:** 3 caracteres.
- **Limite de alta prioridade:** não é possível criar uma tarefa com prioridade `HIGH` se já existem 3 ou mais tarefas de alta prioridade não concluídas.
- **Tarefas atrasadas:** endpoint `/atrasadas/` retorna tarefas com `concluida=false` criadas há mais de 7 dias.

---

## Estrutura do projeto

```
gerenciador_tarefas_api/
├── core/
│   ├── settings.py       # Configurações do projeto
│   ├── urls.py           # URLs raiz
│   ├── wsgi.py
│   └── asgi.py
├── tarefas/
│   ├── migrations/       # Migrations do banco de dados
│   ├── models.py         # Models: Categoria e Tarefa
│   ├── serializers.py    # Serializers com validações
│   ├── views.py          # ViewSets e ações customizadas
│   ├── urls.py           # Rotas do app (Router)
│   └── admin.py          # Configuração do Admin
├── manage.py
├── requirements.txt
└── .gitignore
```
