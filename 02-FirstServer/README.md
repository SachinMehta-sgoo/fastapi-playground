# First FastAPI Server

This lesson covers building and running your first FastAPI server with basic `GET` endpoints, inspecting the auto-generated API documentation, and following a few core backend conventions.

## Prerequisites

- Completed `01-Installation` (Python 3.11+ and [uv](https://docs.astral.sh/uv/))

## Setup

From this directory (`fastapi-playground/02-FirstServer`), install dependencies into the virtual environment:

```bash
uv sync
```

## Run the Server

Start the development server using the FastAPI CLI (auto-reload is enabled by default in `dev` mode):

```bash
uv run fastapi dev main.py
```

By default, the server starts at `http://127.0.0.1:8000`.

> **Dev vs. Prod:** Use `fastapi dev main.py` for local development (auto-reloads on file changes) and `fastapi run main.py` for production (no reload, optimized defaults).

## Available Endpoints

| Method | Path       | Handler        | Purpose                        |
| ------ | ---------- | -------------- | ------------------------------ |
| `GET`  | `/`        | `home`         | Welcome message                |
| `GET`  | `/contact` | `contact`      | Contact information message    |
| `GET`  | `/health`  | `health_check` | Service health check (`ok`)    |

Test them in your browser or with `curl`:

```bash
curl http://127.0.0.1:8000/
# {"message":"Hey Buddy! Welcome to the world of FastAPI"}

curl http://127.0.0.1:8000/contact
# {"message":"Have feedback on this FastAPI tutorial? Open an issue or PR in the repository."}

curl http://127.0.0.1:8000/health
# {"status":"ok"}
```

## Interactive API Docs

FastAPI automatically generates interactive documentation from your code:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`
- **OpenAPI JSON schema:** `http://127.0.0.1:8000/openapi.json`

## Key Takeaways (Quick Revision)

1. **App instance:** `app = FastAPI(...)` creates the ASGI application. Metadata like `title`, `description`, and `version` shows up in `/docs`.
2. **Path operations:** Decorators such as `@app.get("/path")` bind an HTTP method and URL path to a Python function.
3. **No duplicate method + path pairs:** FastAPI matches routes in registration order (top to bottom). If two `@app.get("/contact")` handlers exist, the second one is shadowed and never reached.
4. **Return JSON objects over bare strings:** Returning a `dict` (automatically serialized to JSON with `Content-Type: application/json`) makes it easy to add fields later without breaking clients.
5. **Type hints & docstrings matter:** Return annotations document the response contract, and function docstrings appear directly inside Swagger UI / ReDoc.
6. **Add a `/health` route early:** Real backend services expose a lightweight health check for load balancers, containers, and uptime monitors.

