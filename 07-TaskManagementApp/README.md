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


## Part 8 — Authentication & Authorization (JWT Theory)

In this part, we cover the theory behind securing FastAPI endpoints using **JWT (JSON Web Tokens)** before implementing it in code.

### Authentication vs. Authorization

- **Authentication (AuthN):** Verifies *who* the user is (e.g., logging in with a username and password).
- **Authorization (AuthZ):** Verifies *what* the authenticated user is allowed to do (e.g., accessing only their own tasks).

### Authentication Flow

1. **Register User**
   Collect the user's details and save them to the database:
   - `username`
   - `password` — **never store plain text**; store a one-way **hashed** password (hashing, not encryption, since passwords shouldn't be reversible).
   - `email`
   - `name`
   - `mobile`

2. **Login User**
   - Validate that the `username` exists.
   - Verify the incoming `password` against the stored hashed password.
   - Generate a signed **JWT token** and return it in the response.

3. **Validate User (Protected APIs)**
   - The frontend stores the JWT and attaches it to future requests (typically in the `Authorization: Bearer <token>` header).
   - FastAPI validates the token's signature and expiration before allowing access to protected routes.

```mermaid
flowchart LR
    A[Register User] --> B[Store Hashed Password]
    B --> C[Login Request]
    C --> D{Valid Credentials?}
    D -- Yes --> E[Issue JWT Token]
    E --> F["Client Calls API (Bearer Token)"]
    F --> G[Validate JWT]
    G --> H[Allow Access]
```

> **Key takeaway:** Once the user logs in and receives a JWT, the server doesn't need to re-check their password on every request—it simply verifies the token.

## Part 9 — User Registration & Password Hashing

In this part, we set up the `src/user/` module and build the `POST /user/register` endpoint with password hashing using `pwdlib`.

### Files Added in This Part

- **`src/user/models.py`** — Defines `UserModel`, mapped to the `user_table` table in PostgreSQL with columns `id`, `name`, `username`, `hash_password`, `email`, and `mobile`.
- **`src/user/dtos.py`** — Separates request and response schemas:
  - `UserSchema` — Validates incoming registration data (includes `password`).
  - `UserResponseSchema` — Controls what is sent back (excludes `password` so sensitive data never leaks).
- **`src/user/controllers.py`** — Sets up `PasswordHash.recommended()` from `pwdlib` and `get_password_hash()` to convert plain-text passwords into one-way hashes.
- **`src/user/router.py`** — Exposes `POST /user/register` with `prefix="/user"`, `response_model=UserResponseSchema`, and `status_code=201 Created`.
- **`main.py`** — Imports `UserModel` (so `create_all(engine)` creates `user_table`) and registers `user_routes` with `app.include_router(user_routes)`.

## Part 10 — User Registration Validation & Saving to DB

In this part, we complete the `register` controller in `src/user/controllers.py` by validating duplicate user fields and storing the new user in PostgreSQL.

### 1. Duplicate Checks (Error Handling)

Before creating a user, we query `user_table` and raise `HTTPException(400, ...)` if any unique field is already taken:

- **Username validation** — Rejects duplicate `username` (`"Username Already Exists"`).
- **Email validation** — Rejects duplicate `email` (`"Email Already Exists"`).
- **Mobile validation** — Rejects duplicate `mobile` (`"Mobile Number Already Exists"`).

### 2. Hash & Save to PostgreSQL

1. Hash `body.password` using `get_password_hash(body.password)`.
2. Build a `UserModel` object with the hashed password (`hash_password`).
3. Persist it using `db.add(new_user)`, `db.commit()`, and `db.refresh(new_user)`.
4. Return `new_user`, filtered automatically through `UserResponseSchema` (so `hash_password` is never returned).

> **Tip (Production Best Practice):** In addition to checking duplicates in Python, add `unique=True` to `username`, `email`, and `mobile` in `UserModel`. Database-level unique constraints prevent duplicate accounts even if two requests arrive at the exact same moment.


## Part 11 — User Login API with JWT Tokens

In this part, we build the `POST /user/login` endpoint to verify a user's credentials and issue a signed **JWT (JSON Web Token)** for authentication.

### Files Updated in This Part

- **`src/user/dtos.py`** — Adds `LoginSchema` with `username` and `password` to validate incoming login requests.
- **`src/user/controllers.py`** — Adds:
  - `verify_password(plain_password, hashed_password)` — Uses `password_hash.verify()` (`pwdlib` / Argon2) to compare the plain-text password against the stored hash.
  - `login_user(body, db)` — Finds the user by `username`, verifies the password (raising `401 Unauthorized` if either fails), calculates an expiration time using `settings.EXP_TIME`, signs a JWT containing `{"_id": user.id, "exp": exp_time}` with `settings.SECRET_KEY` and `settings.ALGORITHM`, and returns `{"token": token}`.
- **`src/user/router.py`** — Exposes `POST /user/login` (`200 OK`), calling `controllers.login_user(body, db)`.
- **`src/utils/settings.py`** — Loads the JWT configuration from `.env`: `SECRET_KEY`, `ALGORITHM`, and `EXP_TIME` (in minutes).

> **Tip:** Make sure `SECRET_KEY`, `ALGORITHM` (e.g., `HS256`), and `EXP_TIME` (e.g., `30`) are set in your `.env` file, and keep `SECRET_KEY` private—never commit it to Git.

## Part 12 — Token-Based Authentication (Validate JWT)

In this part, we verify incoming JWT tokens sent in the request `Authorization` header and expose `GET /user/is_auth` to confirm whether the caller is authenticated.

### How Token Validation Works

1. **Read the header** — Extract the token from `request.headers.get("authorization")` and strip the `Bearer ` prefix (`split(" ")[-1]`). Missing tokens raise `401 Unauthorized`.
2. **Decode & verify signature** — Call `jwt.decode(...)` with `settings.SECRET_KEY` and `settings.ALGORITHM`. Tampered or malformed tokens trigger `InvalidTokenError`, returning `401 Unauthorized`.
3. **Check expiry** — Compare the current UTC timestamp against the token's `exp` claim. Expired tokens raise `401 Unauthorized`.
4. **Confirm user exists** — Query `user_table` using `_id` from the token payload. If the user is not found, raise `401 Unauthorized`; otherwise return the user (filtered through `UserResponseSchema`).

### Files Updated in This Part

- **`src/user/controllers.py`** — Adds `is_authenticated(request, db)` to validate the JWT header, expiry, and user record.
- **`src/user/router.py`** — Exposes `GET /user/is_auth` (`200 OK`, `response_model=UserResponseSchema`) calling `controllers.is_authenticated(request, db)`.
- **`src/utils/settings.py` & `.env.example`** — Ensure `SECRET_KEY`, `ALGORITHM`, and `EXP_TIME` are configured in `.env`.

> **Note (PyJWT v2+):** `jwt.decode` uses `algorithms=[settings.ALGORITHM]` (a list), which is required in newer PyJWT versions.


## Part 13 — Protected Routes (Authentication Dependency)

In this part, we move the JWT validation logic into a reusable FastAPI dependency and protect all task endpoints so unauthenticated users cannot view, create, update, or delete tasks.

### Files Updated in This Part

- **`src/utils/helpers.py`** — Defines `is_authenticated(request: Request, db: Session = Depends(get_db))` as a reusable dependency. It validates the `Authorization` Bearer JWT header, checks token expiration, and returns the authenticated `UserModel` (or raises `401 Unauthorized`).
- **`src/tasks/router.py`** — Adds `user: UserModel = Depends(is_authenticated)` to every route under `/tasks`:
  - `POST /tasks/create`
  - `GET /tasks/all_tasks`
  - `GET /tasks/one_task/{task_id}`
  - `PUT /tasks/update_task/{task_id}`
  - `DELETE /tasks/delete_task/{task_id}`

> **Key takeaway:** Using FastAPI's `Depends(is_authenticated)` keeps auth logic in one place (`src/utils/helpers.py`) instead of repeating header/JWT checks inside every route or controller.


## Part 14 — Table Relationships (One-to-Many) & Alembic Migrations

In this part, we link each task to its owner using a **one-to-many** database relationship (`user_table` -> `users_tasks`) and use **Alembic** to alter the existing PostgreSQL table.

### Database Relationship Types

- **One-to-One** — One row in table A links to one row in table B.
- **One-to-Many** — One user can own many tasks (used here).
- **Many-to-Many** — Many rows in table A link to many rows in table B via a join table.

### 1. Update the Task Model & DTO

- **`src/tasks/models.py`** — Adds `user_id = Column(Integer, ForeignKey("user_table.id", ondelete="CASCADE"))` to `TaskModel`. `ondelete="CASCADE"` ensures a user's tasks are automatically removed if the user is deleted.
- **`src/tasks/dtos.py`** — Adds `user_id: int | None = 0` to `TaskResponseSchema` so the owner ID is included in API responses.

### 2. Run Schema Migrations with Alembic

`Base.metadata.create_all(engine)` only creates new tables—it does **not** alter existing ones. Use **Alembic** to apply schema changes safely:

```bash
# Install Alembic
uv add alembic

# Initialize the migrations folder (creates alembic.ini and migrations/)
alembic init migrations
```

Configure **`migrations/env.py`** to use the project's database URL and models:

- Import `settings`, `Base`, `UserModel`, and `TaskModel`.
- Set `config.set_main_option("sqlalchemy.url", settings.DB_CONNECTION)`.
- Set `target_metadata = Base.metadata`.

Then generate and apply the migration:

```bash
alembic revision --autogenerate -m "add user_id to tasks"
alembic upgrade head
```

This creates the migration script in `migrations/versions/5bf79cebf6d7_add_user_id_to_tasks.py` and adds the `user_id` column and foreign key to `users_tasks`.

### 3. Assign `user_id` When Creating a Task

There are two ways to attach `user_id` on `POST /tasks/create`:

1. **Send `user_id` in the request payload** — *Unsafe*: any user could forge another user's ID and assign tasks to them.
2. **Read `user.id` from the authenticated user (`Depends(is_authenticated)`)** — *Recommended*: pass `user` from `src/tasks/router.py` into `controllers.create_task(body, db, user)` and set `user_id=user.id`.

> **Heads-up:**
> - In `migrations/versions/5bf79cebf6d7_add_user_id_to_tasks.py`, the auto-generated `downgrade()` passes `None` as the foreign key constraint name to `op.drop_constraint(...)`. Give the constraint an explicit name if you plan to roll this migration back.

## Part 15 — User Association & Ownership Authorization

In this part, we connect task CRUD operations to the authenticated user so each user can only create, view, update, and delete **their own** tasks.

### Files Updated in This Part

- **`src/tasks/router.py`** — Passes the authenticated `user: UserModel = Depends(is_authenticated)` into `create_task`, `get_tasks`, `update_task`, and `delete_task`.
- **`src/tasks/controllers.py`** —
  - **`create_task(body, db, user)`** — Sets `user_id = user.id` on the new `TaskModel` so every created task is tied to the logged-in user.
  - **`get_tasks(db, user)`** — Filters tasks with `.filter(TaskModel.user_id == user.id).all()` so users only see their own tasks instead of everyone's.
  - **`get_one_task(task_id, db, user)`** — Filters by both `TaskModel.id == task_id` and `TaskModel.user_id == user.id` so users cannot fetch another user's task by ID.
  - **`update_task(body, task_id, db, user)` & `delete_task(task_id, db, user)`** — Check `if one_task.user_id != user.id:` and raise `403 Forbidden` before modifying or deleting a row, and return `one_task` / `None` directly to match their response models.

## Part 16 — Sending Emails with `fastapi-mail`

In this part, we add email support using **`fastapi-mail`** to send a confirmation email when a new user registers.

### Files Updated in This Part

- **`src/utils/main.py`** — Configures SMTP and defines the reusable email helper:
  - `conf = ConnectionConfig(...)` — SMTP server, port, TLS, and sender settings (configured here for Gmail on port `587` with `MAIL_STARTTLS = True`).
  - `async def send_email(emails: List[str])` — Builds an HTML `MessageSchema` and sends it with `await FastMail(conf).send_message(message)`.
- **`src/user/controllers.py`** — Imports `send_email` and makes `register(...)` `async` so it can `await send_email([new_user.email])` after saving the user.
- **`src/user/router.py`** — Updates `POST /user/register` to `async def register(...)` and calls `await controllers.register(...)`.

> **Heads-up:**
> - Email/SMTP settings are loaded from `.env` via `src/utils/settings.py`—see `.env.example` for the required `MAIL_*` keys (`MAIL_USERNAME`, `MAIL_PASSWORD`, `MAIL_FROM`). Never commit real passwords.
> - In the current codebase, `await send_email([new_user.email])` is commented out in favor of `BackgroundTasks` (covered in the next part).


## Part 17 — Background Tasks in FastAPI

In this part, we move email sending into a FastAPI **`BackgroundTasks`** job so `POST /user/register` responds immediately instead of waiting for the SMTP server.

### Why Use Background Tasks?

Heavy or slow operations (like sending emails, generating reports, or calling third-party APIs) shouldn't block the client's HTTP response. FastAPI's `BackgroundTasks` schedules the function to run **after** the response is returned.

### Files Updated in This Part

- **`src/user/router.py`** — Imports `BackgroundTasks` from `fastapi`, injects `bg_task: BackgroundTasks` into `POST /user/register`, and passes it to `controllers.register(body, db, bg_task)`.
- **`src/user/controllers.py`** — Accepts `bg_task: BackgroundTasks` and replaces `await send_email([new_user.email])` with:
  ```python
  bg_task.add_task(send_email, [new_user.email])
  ```

> **Tip:** `bg_task.add_task(...)` works with both sync and `async` functions. Use it for lightweight post-response tasks; for heavy, retriable, or distributed workloads, consider a dedicated task queue (such as Celery, ARQ, or RQ).