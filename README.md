# Лабораторна робота 3 - Cursor Pagination

## Опис
REST API для управління бібліотекою книг з використанням **Cursor-based Pagination** замість Limit-Offset.

### Виконані вимоги
- ✅ Дані зберігаються в **PostgreSQL**
- ✅ Використано **SQLAlchemy 2.0 (async)**
- ✅ Реалізовано **Cursor Pagination** (`cursor` + `limit`)
- ✅ База даних і API в окремих Docker контейнерах
- ✅ Підтримка фільтрації (`status`, `author`)
- ✅ Підтримка сортування (`title`, `year`)
- ✅ Стабільне сортування через `id`

## Структура проекту
```bash
fastapi-library-lab-3/
├── app/
│   ├── main.py
│   ├── api/books.py
│   ├── schemas/book.py
│   ├── models/book.py
│   ├── repository/book_repository.py
│   ├── services/book_service.py
│   ├── database.py
│   └── core/config.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

Як запустити
docker compose up -d --build

Документація: http://127.0.0.1:8000/docs

Метод,Ендпоінт,Опис
POST,/books/,Додати книгу
GET,/books/?limit=10&cursor=...,Отримати книги з Cursor Pagination
GET,/books/{book_id},Отримати книгу за ID
DELETE,/books/{book_id},Видалити книгу

Параметри для GET /books/

limit — кількість елементів на сторінку
cursor — курсор для наступної сторінки
status, author, sort_by, sort_order — фільтри та сортування

Cursor Pagination працює так:

Робиш запит з limit=3
У відповіді приходить next_cursor
Наступний запит — з цим cursor + limit=3

Статус
Лабораторна робота виконана повністю.
Cursor Pagination протестовано через Swagger UI.