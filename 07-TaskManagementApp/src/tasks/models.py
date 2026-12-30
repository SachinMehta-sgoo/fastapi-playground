from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from src.utils.db import Base


# Database model for the "users_tasks" table.
# Inheriting from Base tells SQLAlchemy this class is a table.
class TaskModel(Base):
    __tablename__ = "users_tasks"  # Table name in PostgreSQL

    id = Column(Integer, primary_key=True)  # Unique ID for each task
    title = Column(String)
    description = Column(String)
    is_completed = Column(Boolean, default=False)  # False by default

    # Foreign key linking each task to its owner; deleting the user cascades to their tasks.
    user_id = Column(Integer, ForeignKey("user_table.id", ondelete="CASCADE"))