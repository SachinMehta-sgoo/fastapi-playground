# Task Management App

## Part 1 — Connect PostgreSQL with SQLAlchemy

In this part, we connect FastAPI to a local **PostgreSQL** database using **SQLAlchemy** and load the connection string safely from a `.env` file via `pydantic-settings`.

### 1. Create the Database & User (PostgreSQL)

After installing PostgreSQL (e.g., in WSL or locally) and connecting via **pgAdmin 4**, run:

```sql
-- Create a database
CREATE DATABASE fastapi_db;

-- Create a separate application user (avoid using the default superuser)
CREATE USER fastapi_user WITH PASSWORD 'YourStrongPassword';

-- Give the application user access to the database
GRANT ALL PRIVILEGES ON DATABASE fastapi_db TO fastapi_user;
```

### 2. Configure `.env`

Add your connection string to `.env` (never commit real passwords to Git):

```env
DB_CONNECTION="postgresql://username:password@hostname:5432/database_name"
```

### 3. Files Added in This Part

- **`src/utils/settings.py`** — Loads and validates `DB_CONNECTION` from `.env` using `BaseSettings` (`pydantic-settings`). Uses `extra="ignore"` so unrelated env variables don't cause startup errors.
- **`src/utils/db.py`** — Sets up the SQLAlchemy layer:
  - `Base = declarative_base()` — Parent class for all database models.
  - `engine = create_engine(...)` — Manages the PostgreSQL connection pool.
  - `LocalSession = sessionmaker(bind=engine)` — Factory for creating DB sessions.
  - `get_db()` — FastAPI dependency (`try / yield / finally`) that opens one session per request and always closes it afterward, even if an error occurs.




## Part 2 — Create Database Models (SQLAlchemy ORM)

In this part, we define our first database table as a Python class using **SQLAlchemy ORM**.

- **`src/tasks/models.py`** — Defines `TaskModel`, which maps to the `users_tasks` table in PostgreSQL with columns `id` (primary key), `title`, `description`, and `is_completed` (defaults to `False`).
- **`main.py`** — Imports `TaskModel` so SQLAlchemy registers the table, and calls `Base.metadata.create_all(engine)` to create the table in PostgreSQL if it doesn't exist yet.

> **Tip:** Importing the model before calling `create_all(engine)` is required—otherwise SQLAlchemy won't know the table exists.


## Part 3 — Create POST Endpoint (Insert Data)

In this part, we add the `POST /tasks/create` endpoint to save a new task in PostgreSQL.

1. Keep `Base.metadata.create_all(engine)` commented out in `main.py` once the empty table is created.
2. **`src/tasks/controllers.py` (`create_task`)** — Converts the validated `TaskSchema` to a dict with `model_dump()`, creates a `TaskModel` object, and runs the 3 standard SQLAlchemy write steps:
   - `db.add(new_task)` — Stage the row to be inserted.
   - `db.commit()` — Save it to PostgreSQL.
   - `db.refresh(new_task)` — Reload it from the DB so generated fields like `id` are populated.
3. **`src/tasks/router.py` (`POST /tasks/create`)** — Injects a DB session with `Depends(get_db)` and calls `controllers.create_task(body, db)`.


## Part 4 — Create GET Endpoint (Fetch All Tasks)

In this part, we add the `GET /tasks/all_tasks` endpoint to fetch all saved tasks from PostgreSQL.

- **`src/tasks/controllers.py` (`get_tasks`)** — Runs `db.query(TaskModel).all()` (equivalent to `SELECT * FROM users_tasks`) and returns the list of tasks.
- **`src/tasks/router.py` (`GET /tasks/all_tasks`)** — Injects a DB session with `Depends(get_db)` and calls `controllers.get_tasks(db)`.

## Part 5 — Fetch a Single Task by ID

In this part, we add the `GET /tasks/one_task/{task_id}` endpoint to fetch one task by its ID and handle missing records with a `404` error.

- **`src/tasks/controllers.py` (`get_one_task`)** — Looks up the row by primary key with `db.query(TaskModel).get(task_id)`. If not found, raises `HTTPException(404, detail="Task ID is incorrect")`.
- **`src/tasks/router.py` (`GET /tasks/one_task/{task_id}`)** — Reads `task_id` from the URL path and calls `controllers.get_one_task(task_id, db)`.

### Common HTTP Status Codes

| Group | Meaning           | Common examples                                  |
| ----- | ----------------- | ------------------------------------------------ |
| `2xx` | Success           | `200 OK`, `201 Created`, `204 No Content`        |
| `4xx` | Client error      | `400 Bad Request`, `401 Unauthorized`, `404 Not Found`, `422 Validation Error` |
| `5xx` | Server error      | `500 Internal Server Error`                      |

## Part 6 — Update & Delete Tasks (Complete CRUD)

In this part, we complete CRUD by adding **Update (`PUT`)** and **Delete (`DELETE`)** endpoints for tasks.

- **Update (`PUT /tasks/update_task/{task_id}`)**
  - `controllers.py` (`update_task`) — Fetches the task (or raises `404`), loops through `body.model_dump()` using `setattr()` to update each field, then runs `db.add`, `db.commit`, and `db.refresh`.
  - `router.py` — Takes `task_id` from the path and the updated body as `TaskSchema`.
- **Delete (`DELETE /tasks/delete_task/{task_id}`)**
  - `controllers.py` (`delete_task`) — Fetches the task (or raises `404`), then runs `db.delete(one_task)` and `db.commit()` to remove it from PostgreSQL.
  - `router.py` — Takes `task_id` from the path and calls `controllers.delete_task(task_id, db)`.

Lecture 13, video 14 Production-Ready FastAPI - Improve Endpoints & Best Practices

1. Delete function should return None as a best practise.
2. Instead of sending/returning the message as a string, we should send a http status code as a best practise
3. We can also define a dtos for our route paths. For example we are sending full list, but we dont want that it should return all of them. For exaple username and password. the user send both, but password will not be send as response.
4. Always define the type of db i.e., session