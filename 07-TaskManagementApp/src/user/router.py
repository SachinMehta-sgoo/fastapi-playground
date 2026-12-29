from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.user.dtos import UserSchema, UserResponseSchema
from src.user import controllers

# All routes in this file will start with /user
user_routes = APIRouter(prefix="/user")

# POST /user/register — creates a new user and returns safe user data (no password)
@user_routes.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def register(body: UserSchema, db:Session=Depends(get_db)):
    return controllers.register(body, db)