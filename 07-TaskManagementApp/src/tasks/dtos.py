from pydantic import BaseModel


# Input schema — validates the JSON body sent by the client.
class TaskSchema(BaseModel):
    title: str
    description: str
    is_completed: bool = False


# Output schema — controls what fields the API sends back in the response.
# Helps hide sensitive fields (like passwords) from API responses.
class TaskResponseSchema(BaseModel):
    id: int
    title: str
    description: str
    is_completed: bool
    user_id: int | None = 0  # Owner user ID (nullable for tasks created before the migration)