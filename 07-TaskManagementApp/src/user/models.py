from sqlalchemy import Column, String, Integer, DateTime, Boolean
from src.utils.db import Base

# Database table model for storing registered users
class UserModel(Base):
    __tablename__ = "user_table"

    id = Column(Integer, primary_key=True)             # Auto-increment primary key
    name = Column(String)
    username = Column(String, nullable=False)          # Required login username
    hash_password = Column(String, nullable=False)     # Hashed password (never plain text)
    email = Column(String)
    mobile = Column(String)