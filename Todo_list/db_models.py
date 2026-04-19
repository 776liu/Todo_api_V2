from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime
from Todo_list.database import Base

class Todo(Base):
    """Todo模型"""
    __tablename__ = "todo"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(50), nullable=False)
    description = Column(String(100))
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)