from fastapi import APIRouter, Depends, status
from src.tasks import controllers
from src.tasks.dtos import TaskSchema, TaskResponseSchema
from src.utils.db import get_db
from typing import List
from sqlalchemy.orm import Session
from src.utils.helpers import is_authenticated
from src.user.models import UserModel

task_routes = APIRouter(prefix="/tasks")

# POST /tasks/create — validates request body and creates a new task for the logged-in user.
# Depends(get_db) provides a DB session; Depends(is_authenticated) requires a valid JWT.
@task_routes.post("/create", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema, db:Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.create_task(body, db, user)


# GET /tasks/all_tasks — returns all tasks owned by the logged-in user.
@task_routes.get("/all_tasks", response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_tasks(db:Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.get_tasks(db, user)


# GET /tasks/one_task/{task_id} — returns a single task owned by the logged-in user (404 if missing).
@task_routes.get("/one_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def get_one_task(task_id:int, db:Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.get_one_task(task_id, db, user)

# PUT /tasks/update_task/{task_id} — updates an existing task by ID.
@task_routes.put("/update_task/{task_id}", response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def update_task(body:TaskSchema,task_id:int, db:Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.update_task(body, task_id, db, user)

# DELETE /tasks/delete_task/{task_id} — removes a task by ID (returns 204).
@task_routes.delete("/delete_task/{task_id}", response_model=None, status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db:Session = Depends(get_db), user: UserModel = Depends(is_authenticated)):
    return controllers.delete_task(task_id, db, user)