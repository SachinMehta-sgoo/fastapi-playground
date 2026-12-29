from fastapi import FastAPI
from src.utils.db import Base, engine
# Import models so SQLAlchemy knows about the tables before create_all() runs.
from src.tasks.models import TaskModel
from src.tasks.router import task_routes

# Creates all tables defined with Base if they don't exist yet.
# Base.metadata.create_all(engine)

app = FastAPI(title= "This is Basic Task Management Application.")

app.include_router(task_routes)