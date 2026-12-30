from pydantic import BaseModel

class UserSchema(BaseModel):
    name: str
    username: str
    password: str
    email: str
    mobile: str

class UserResponseSchema(BaseModel):
    name: str
    username: str
    id: int
    email: str
    mobile: str

class LoginSchema(BaseModel):
    username: str
    password: str