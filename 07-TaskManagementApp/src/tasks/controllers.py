from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException, status
from src.user.models import UserModel


# Creates a new task row in PostgreSQL owned by the logged-in user and returns it.
def create_task(body:TaskSchema, db:Session, user:UserModel):
    data = body.model_dump()  # Convert Pydantic model to a Python dict
    new_task = TaskModel(title = data["title"], description = data["description"], is_completed = data["is_completed"], user_id = user.id)

    db.add(new_task)      # Stage the new row for insert
    db.commit()           # Save changes to the database
    db.refresh(new_task)  # Reload row from DB (fills in the generated id)

    # return{
    #     "status": "Task Created Successfully",
    #     "data": new_task
    # }
    return new_task


# Fetches and returns all task rows owned by the logged-in user.
def get_tasks(db:Session, user:UserModel):
    # Equivalent to: SELECT * FROM users_tasks WHERE user_id = <user.id>
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    # return {
    #     "status": "All Tasks",
    #     "data": tasks
    # }
    return tasks


# Fetches one task by its ID for the logged-in user. Raises 404 if missing or not owned by the user.
def get_one_task(task_id: int, db: Session, user: UserModel):
    one_task = db.query(TaskModel).filter(TaskModel.id == task_id, TaskModel.user_id == user.id).first()
    if not one_task:
        raise HTTPException(404, detail="Task ID is incorrect")

    return one_task


# Updates an existing task by ID if owned by the logged-in user. Raises 404/403 otherwise.
def update_task(body:TaskSchema, task_id: int, db: Session, user: UserModel):
    one_task: TaskModel = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task ID is incorrect")
    if one_task.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this task")

    # one_task.title = body.title
    # one_task.description = body.description
    # one_task.is_completed = body.is_completed

    # Update every field from the request body on the DB object.
    body = body.model_dump()
    for field, value in body.items():
        setattr(one_task, field, value)

    db.add(one_task)
    db.commit()           # Save updated values to the database
    db.refresh(one_task)  # Reload the updated row from DB

    return one_task


# Deletes a task by ID if owned by the logged-in user. Raises 404/403 otherwise.
def delete_task(task_id: int, db: Session, user: UserModel):
    one_task: TaskModel = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail="Task ID is incorrect")
    if one_task.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this task")

    db.delete(one_task)  # Mark the row for deletion
    db.commit()          # Permanently remove it from the database

    return None