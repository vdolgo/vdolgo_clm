# CLM — Contract Lifecycle Management

Система управления жизненным циклом договоров: WebApp + мобильное PWA-приложение.

## Стек

- **Backend:** Python 3.12, FastAPI, SQLAlchemy 2 (async), Alembic, Pydantic v2
- **Frontend:** React 18 + TypeScript + Vite + PWA (`vite-plugin-pwa`)
- **БД:** PostgreSQL 16
- **Файловое хранилище:** MinIO (S3-совместимое) — для PDF/DOCX договоров
- **Аутентификация:** JWT (access + refresh)
- **Инфраструктура:** Docker Compose

## Структура репозитория

```
.
├── backend/            # FastAPI сервис
│   ├── app/
│   │   ├── api/        # HTTP-роуты
│   │   ├── core/       # конфиг, безопасность
│   │   ├── db/         # сессии, base
│   │   ├── models/     # SQLAlchemy модели
│   │   ├── schemas/    # Pydantic схемы
│   │   └── services/   # бизнес-логика
│   ├── alembic/        # миграции БД
│   └── tests/
├── frontend/           # React + Vite + PWA
│   └── src/
│       ├── api/
│       ├── components/
│       ├── pages/
│       └── store/
├── docker-compose.yml
└── .env.example
```

## Быстрый старт

```bash
# 1. Склонировать и перейти в папку
git clone <repo-url>
cd vdolgo_clm

# 2. Скопировать переменные окружения
cp .env.example .env

# 3. Поднять всё в Docker
docker compose up -d --build

# 4. Применить миграции
docker compose exec backend alembic upgrade head
```

После запуска:

| Сервис           | URL                            |
|------------------|--------------------------------|
| WebApp (Vite)    | http://localhost:5173          |
| API (Swagger UI) | http://localhost:8000/docs     |
| API (ReDoc)      | http://localhost:8000/redoc    |
| MinIO Console    | http://localhost:9001          |
| PostgreSQL       | localhost:5432                 |

## Локальная разработка без Docker

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Миграции

```bash
# создать миграцию
docker compose exec backend alembic revision --autogenerate -m "описание"

# применить
docker compose exec backend alembic upgrade head
```

## Модель предметной области (MVP)

- **User** — пользователь системы (роли: admin, lawyer, manager, viewer)
- **Counterparty** — контрагент (ИНН, наименование, реквизиты)
- **Contract** — договор (номер, тип, предмет, суммы, срок, статус)
- **ContractFile** — приложенный файл (хранится в MinIO)
- **ContractEvent** — история изменений / жизненного цикла

Статусы договора: `draft → review → approved → signed → active → expired | terminated`

## PWA / Мобильная версия

Фронтенд собирается как PWA — устанавливается на телефон через «Добавить на главный экран».
Поддерживается offline-режим (service worker), push-нотификации будут добавлены позже.
