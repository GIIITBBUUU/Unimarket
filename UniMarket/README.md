# UniMarket

Платформа для покупки и продажи товаров между студентами университета.

## Технологии

- **Backend**: FastAPI 0.104+
- **Database**: PostgreSQL / SQLite + SQLAlchemy
- **Python**: 3.10+
- **Migrations**: Alembic

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/YOUR_USERNAME/UniMarket.git
cd UniMarket
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Настройте `.env` (скопируйте из `.env.example`):
```bash
cp .env.example .env
```

5. Сгенерируйте SECRET_KEY:
```bash
python scripts/generate_secret.py
```

6. Примените миграции:
```bash
alembic upgrade head
```

7. (Опционально) Заполните тестовыми данными:
```bash
python scripts/seed_data.py
```

8. Запустите сервер:
```bash
python src/main.py
```

## Документация

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Структура проекта

```
UniMarket/
├── src/
│   ├── crud/           # CRUD операции
│   ├── models/         # SQLAlchemy модели
│   ├── routers/        # API endpoints
│   ├── schemas/        # Pydantic схемы
│   ├── config.py       # Конфигурация
│   ├── database.py     # Подключение к БД
│   ├── dependencies.py # DI зависимости
│   └── main.py         # Точка входа
├── tests/              # Тесты
├── alembic/            # Миграции
├── scripts/            # Вспомогательные скрипты
├── .env                # Переменные окружения
└── requirements.txt
```

## Тесты

```bash
pytest tests/ -v
```

## Миграции

```bash
# Создать миграцию
alembic revision --autogenerate -m "описание"

# Применить миграции
alembic upgrade head

# Откатить последнюю
alembic downgrade -1
```
