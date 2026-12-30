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

## Part 7 — Improve Endpoints & Best Practices

In this part, we refine our CRUD endpoints to follow cleaner backend practices:

1. **Return `None` on `DELETE` with `204 No Content`** — After deleting a record, return no body (`response_model=None`, `status_code=status.HTTP_204_NO_CONTENT`).
2. **Use HTTP status codes instead of string messages** — Let `200`, `201`, `204`, and `404` communicate success or failure instead of returning `{"status": "..."}` with `200 OK` everywhere.
3. **Separate request and response DTOs (`src/tasks/dtos.py`)** — Use `TaskSchema` for incoming data and `TaskResponseSchema` (via `response_model=...`) for outgoing data. This ensures internal or sensitive fields (like a user's password) are never accidentally sent back in a response.
4. **Always type-hint `db: Session`** — Explicitly typing the database dependency gives better editor autocomplete, catches mistakes early, and makes the code easier to read.

> **Heads-up:** In `controllers.py`, `get_one_task`, `update_task`, and `delete_task` still return `{"status": ...}` wrapper dicts from earlier steps, which won't match `response_model=TaskResponseSchema` / `None` unless they return the task object (or `None` for delete) directly. Also check `PUT /tasks/update_task/{task_id}`—it normally returns `200 OK` rather than `201 Created`.


Lecture 14 video 15 FastAPI Authentication & Authorization - JWT & Security Guide

Basic theory on:
what is authentication, authentication flow, register user, login user, validate user

first we have to register the user.
1. username
2. password, encrypted hashed password.
3. email
4. name
5. mobile

Login of the user:
validate username
validate password
genereate jwt token

jwt token is then send as response token to frontend so that the jwt token is then attached when the other api is called and token is validated as well.

Lecture 15 video 16 User Registration in FastAPI - Sign Up with Password Hashing | Tutorial #fastapi

For this, create the models, dtos, router and controller under the user.


Lecture 16 video 17 User Registration Part 2 - Advanced Validation & Error Handling

In the above lesson we just implemented on how to store the user details. We were not storing in db.

Now, we have to do that but before that:
we need to check:
1. username validation
2. email validation
3. mobile validation

and also completed the controller

Lecture 17 video 18 Build Login API with JWT Tokens - User Authentication in FastAPI

Create the controller for the login page. Secondly, Create its class in dtos and router as well

Also, implemented the jwt token.

Lecture 18 Token-Based Authentication - Secure API Endpoints in FastAPI

Validate token.
token is sent using headers.
also encrypted using secret
added the expiry as well


Lecture 19 video 20 Create Protected Routes - Secure Endpoints with Authentication in FastAPI

Now, we want if our user is not logged in it should not edit or update any task.
so now we are going to create the helper function for this and add this dependency in the particular route

after creating this dependency we added that in all the routes associated in tasks