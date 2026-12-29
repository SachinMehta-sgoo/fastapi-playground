from fastapi import APIRouter, Depends, status
from src.tasks import controllers
from src.tasks.dtos import TaskSchema, TaskResponseSchema
from src.utils.db import get_db
from typing import List
from sqlalchemy.orm import Session

task_routes = APIRouter(prefix="/tasks")

# POST /tasks/create — validates request body and creates a new task.
# Depends(get_db) gives this route a DB session and closes it afterwards.
@task_routes.post("/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema, db:Session = Depends(get_db)):
    return controllers.create_task(body, db)


# GET /tasks/all_tasks — returns all tasks from the database.
@task_routes.get("/all_tasks", response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_tasks(db:Session = Depends(get_db)):
    return controllers.get_tasks(db)


# GET /tasks/one_task/{task_id} — returns a single task by ID (404 if missing).
@task_routes.get("/one_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def get_one_task(task_id:int, db:Session = Depends(get_db)):
    return controllers.get_one_task(task_id, db)

# PUT /tasks/update_task/{task_id} — updates an existing task by ID.
@task_routes.put("/update_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def update_task(body:TaskSchema,task_id:int, db:Session = Depends(get_db)):
    return controllers.update_task(body, task_id, db)

# DELETE /tasks/delete_task/{task_id} — removes a task by ID (returns 204).
@task_routes.delete("/delete_task/{task_id}", response_model=None, status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db:Session = Depends(get_db)):
    return controllers.delete_task(task_id, db)