# Books API

API REST para gerenciamento de livros, desenvolvida com Django REST Framework.

## Tecnologias

- Python 3.11
- Django 4.2
- Django REST Framework
- SQLite
- Docker

## Rotas disponíveis

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | /api/books/ | Lista todos os livros |
| POST | /api/books/ | Cadastra um novo livro |
| GET | /api/books/{id}/ | Retorna um livro específico |
| PUT | /api/books/{id}/ | Atualiza um livro completo |
| PATCH | /api/books/{id}/ | Atualiza campos específicos |
| DELETE | /api/books/{id}/ | Remove um livro |

## Campos do livro

| Campo | Tipo | Descrição |
|-------|------|-----------|
| title | string | Título do livro |
| author | string | Nome do autor |
| genre | string | Gênero (ficcao, romance, terror, biografia, ciencia, historia, outro) |
| year | integer | Ano de publicação |
| pages | integer | Número de páginas |
| available | boolean | Se está disponível |

## Executar com Docker

```bash
docker pull SEU_USUARIO/books-api
docker run -p 8000:8000 SEU_USUARIO/books-api
```

Acesse: http://localhost:8000/api/books/

## Executar localmente

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Exemplo de requisição

**POST /api/books/**
```json
{
  "title": "Dom Casmurro",
  "author": "Machado de Assis",
  "genre": "romance",
  "year": 1899,
  "pages": 256,
  "available": true
}
```

**Resposta:**
```json
{
  "id": 1,
  "title": "Dom Casmurro",
  "author": "Machado de Assis",
  "genre": "romance",
  "year": 1899,
  "pages": 256,
  "available": true,
  "created_at": "2025-06-08T12:00:00Z"
}
```
