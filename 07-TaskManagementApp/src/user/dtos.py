from pydantic import BaseModel

# Request schema: data required when registering a user
class UserSchema(BaseModel):
    name: str
    username: str
    password: str
    email: str
    mobile: str

# Response schema: data sent back to client (excludes password for security)
class UserResponseSchema(BaseModel):
    name: str
    username: str
    id: int
    email: str
    mobile: str

# Request schema: credentials required when logging in
class LoginSchema(BaseModel):
    username: str
    password: str