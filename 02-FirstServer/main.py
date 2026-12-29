from fastapi import FastAPI

# Create the FastAPI application instance.
# Metadata passed here automatically appears in Swagger UI (/docs) and ReDoc (/redoc).
# Or We can simply use: app = FastAPI()

app = FastAPI(
    title="My First FastAPI Server",
    description="Basic GET endpoints demonstrating routing, JSON responses, and OpenAPI docs.",
    version="0.1.0",
)


@app.get("/")
def home():
    """Return a welcome message from the root endpoint."""
    return {"message": "Hey Buddy! Welcome to the world of FastAPI"}


# Note: Avoid registering duplicate (HTTP method + path) routes.
# FastAPI evaluates routes top-to-bottom, so a second @app.get("/contact")
# would be shadowed by the first and never execute.


@app.get("/contact")
def contact():
    """Return contact instructions for tutorial feedback."""
    return {
        "message": "Have feedback on this FastAPI tutorial? Open an issue or PR in the repository."
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """Lightweight health check endpoint used by monitors and load balancers."""
    return {"status": "ok"}
