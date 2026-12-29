# fastapi-playground

A step-by-step learning repository for building backend APIs with **FastAPI**, **Pydantic**, **SQLAlchemy**, **PostgreSQL**, and **uv** — progressing from initial installation to a structured CRUD Task Management application.

---

## Prerequisites

- **Python 3.11+**
- **[uv](https://docs.astral.sh/uv/)** (package and environment manager)
- **PostgreSQL** (required only for `07-TaskManagementApp`)

---

## Learning Roadmap

Each folder is a self-contained project with its own `pyproject.toml`, dependencies, and detailed `README.md`.

| #  | Lesson | Type | What You'll Learn |
| -- | ------ | ---- | ----------------- |
| 01 | [01-Installation](./01-Installation/README.md) | Code | Installing `fastapi[standard]` with `uv` and verifying the installed version |
| 02 | [02-FirstServer](./02-FirstServer/README.md) | Code | Running your first FastAPI server, basic `GET` routes (`/`, `/contact`, `/health`), and auto-generated Swagger UI / ReDoc |
| 03 | [03-Parameters](./03-Parameters/README.md) | Code | Path vs. query parameters, required vs. optional params, type validation (`422`), `HTTPException` (`404`), and `request.query_params` |
| 04 | [04-HttpMethods](./04-HttpMethods/README.md) | Notes | HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), CRUD mapping, safety vs. idempotency, and testing tools |
| 05 | [05-ImplementMethods](./05-ImplementMethods/README.md) | Code | Full in-memory CRUD with Pydantic DTOs (`ProductDTO`, `ProductPatchDTO`), `model_dump(exclude_unset=True)`, and RESTful status codes |
| 06 | [06-FolderStructure](./06-FolderStructure/README.md) | Notes | Feature-based (domain-driven) architecture: `router.py`, `controllers.py`, `dtos.py`, `models.py`, and shared `utils/` |
| 07 | [07-TaskManagementApp](./07-TaskManagementApp/README.md) | Project | Full CRUD Task Management API with **PostgreSQL**, **SQLAlchemy ORM**, `pydantic-settings`, `APIRouter`, `Depends(get_db)`, and separate request/response DTOs |

---

## Repository Structure

```text
fastapi-playground/
├── 01-Installation/         # Setup & verify FastAPI with uv
├── 02-FirstServer/          # First server, basic GET routes, /docs & /health
├── 03-Parameters/           # Path & query parameters with mock product data
├── 04-HttpMethods/          # HTTP methods & CRUD concepts (guide)
├── 05-ImplementMethods/     # Full CRUD API with Pydantic DTOs (in-memory)
├── 06-FolderStructure/      # Production folder structure (guide)
├── 07-TaskManagementApp/    # PostgreSQL + SQLAlchemy Task Management API
│   ├── src/
│   │   ├── tasks/           # router, controllers, dtos, models
│   │   ├── user/            # Scaffolded placeholder for user module
│   │   └── utils/           # db, settings, constants, helpers
│   ├── main.py              # FastAPI app entry point & router registration
│   └── .env                 # Local DB connection string (never commit real secrets)
└── README.md
```

---

## Quick Start

Navigate into any runnable lesson folder (for example, `02-FirstServer`), sync its dependencies, and start the dev server:

```bash
cd 02-FirstServer
uv sync
uv run fastapi dev main.py
```

For `01-Installation`, run the verification script instead:

```bash
cd 01-Installation
uv sync
uv run python main.py
```

For `07-TaskManagementApp`, configure your PostgreSQL connection string in `.env` before starting the server:

```env
DB_CONNECTION="postgresql://username:password@hostname:5432/database_name"
```

```bash
cd 07-TaskManagementApp
uv sync
uv run fastapi dev main.py
```

---

## Interactive API Docs

While any FastAPI server lesson is running (`http://127.0.0.1:8000`), FastAPI provides built-in documentation:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`
- **OpenAPI Schema:** `http://127.0.0.1:8000/openapi.json`

---

## Tech Stack

- **[FastAPI](https://fastapi.tiangolo.com/)** — Modern, async-ready Python web framework
- **[Pydantic](https://docs.pydantic.dev/)** & **`pydantic-settings`** — Request/response validation and environment configuration
- **[SQLAlchemy](https://www.sqlalchemy.org/)** — ORM and database session management
- **[PostgreSQL](https://www.postgresql.org/)** (`psycopg2-binary`) — Relational database for the task app
- **[uv](https://docs.astral.sh/uv/)** — Fast Python package and virtual environment manager
