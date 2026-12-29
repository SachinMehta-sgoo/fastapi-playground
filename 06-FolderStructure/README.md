# Production Folder Structure in FastAPI

Putting everything in a single `main.py` works great for learning, but real-world apps quickly become hard to read, test, and maintain.

This lesson explains a clean, **feature-based (domain-driven) folder structure** using a **Task Management App** (Users, Tasks, and shared Utilities) as the example — the same pattern you'll build in the next lesson.

---

## Project Setup Checklist

When starting a real FastAPI project:

1. Create a virtual environment and install dependencies (`uv sync` / `uv add "fastapi[standard]"`).
2. Add a `.env` file for secrets and environment-specific settings (and a `.env.example` with dummy values for teammates).
3. Add a `.gitignore` so `.venv/`, `__pycache__/`, and `.env` are **never** committed to Git.
4. Keep `main.py` focused on wiring the app together (app metadata, middleware, mounting routers).

---

## Recommended Folder Structure

```text
task-management-app/
├── src/
│   ├── tasks/              # Feature module: Tasks
│   │   ├── __init__.py
│   │   ├── router.py       # API routes (URL paths, HTTP methods, status codes)
│   │   ├── controllers.py  # Business logic (called by router)
│   │   ├── dtos.py         # Pydantic schemas (request & response validation)
│   │   └── models.py       # Database models (tables / ORM classes)
│   ├── user/               # Feature module: Users / Accounts
│   │   ├── __init__.py
│   │   ├── router.py
│   │   ├── controllers.py
│   │   ├── dtos.py
│   │   └── models.py
│   └── utils/              # Shared utilities used across features
│       ├── __init__.py
│       ├── db.py           # Database engine, session, and connection setup
│       ├── constants.py    # App-wide constants and enums
│       └── helpers.py      # Reusable helper functions (hashing, formatting, etc.)
├── main.py                 # Entry point: creates FastAPI app & registers routers
├── .env                    # Secret config (NEVER commit)
├── .env.example            # Template showing required env variables (safe to commit)
├── .gitignore              # Tells Git which files/folders to ignore
├── pyproject.toml          # Project metadata & dependencies (with uv)
└── uv.lock                 # Locked dependency versions (with uv)
```

*(If a team uses `pip` instead of `uv`, `requirements.txt` replaces `pyproject.toml` and `uv.lock`.)*

---

## Responsibility of Each File

| File             | Responsibility                                                     | Keep out of this file                     |
| ---------------- | ------------------------------------------------------------------ | ----------------------------------------- |
| `main.py`        | Create `app = FastAPI(...)` and include feature routers            | Route logic, DB queries                   |
| `router.py`      | Define `APIRouter`, endpoints, path/query params, and status codes | Complex business logic, raw DB setup      |
| `controllers.py` | Implement business rules and coordinate database reads/writes      | FastAPI routing decorators (`@app.get`)   |
| `dtos.py`        | Define Pydantic `BaseModel` schemas for request/response bodies    | Database table definitions                |
| `models.py`      | Define database tables / ORM models (e.g., SQLAlchemy)             | Request validation logic                  |
| `utils/db.py`    | Configure DB connection and session dependency                     | Feature-specific CRUD queries             |
| `utils/constants.py` | Shared static values, enums, error messages                    | Secrets or API keys (put those in `.env`) |
| `utils/helpers.py`   | Small reusable functions used by multiple modules              | Endpoint logic                            |
| `__init__.py`    | Marks the directory as a Python package so imports work cleanly    | Heavy startup code                        |

---

## Request Flow

When a client sends `POST /tasks`:

```text
Client
  └──▶ main.py              (routes request to tasks router)
         └──▶ router.py     (validates JSON using dtos.py)
                └──▶ controllers.py  (runs business logic using models.py & utils/db.py)
                       └──▶ Database
```

Each layer has **one clear job**, so changing validation rules (`dtos.py`), database columns (`models.py`), or business logic (`controllers.py`) stays isolated.

---

## Key Takeaways (Quick Revision)

1. **Group by feature** (`tasks/`, `user/`), not just one giant folder of all models and all routes — related files stay right next to each other.
2. **Separate concerns:** `router.py` handles HTTP, `controllers.py` handles logic, `dtos.py` handles validation, and `models.py` handles database structure.
3. **Keep `main.py` thin:** just create the `FastAPI()` instance and call `app.include_router(...)` for each feature module.
4. **Never commit secrets or `.venv/`:** keep secrets in `.env`, list `.env` and `.venv/` in `.gitignore`, and share `.env.example` instead.
5. **Know `APIRouter`:** each feature module exposes its own `router = APIRouter(prefix="/tasks", tags=["Tasks"])`, which keeps URLs organized and groups endpoints nicely in `/docs`.
