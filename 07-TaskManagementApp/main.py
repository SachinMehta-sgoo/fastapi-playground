from fastapi import FastAPI
from src.utils.db import Base, engine
from src.tasks.models import TaskModel
from src.tasks.router import task_routes

# Base.metadata.create_all(engine) Used To test the DB connection. 

app = FastAPI(title= "This is Basic Task Management Application.")

app.include_router(task_routes)