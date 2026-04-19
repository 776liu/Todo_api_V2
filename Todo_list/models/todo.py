
from pydantic import BaseModel,Field
from typing import Optional

class TodoBase(BaseModel):
    """基础代办事项模型"""
    title: str = Field(...,min_length=1,description="Todo标题")
    description: Optional[str] = Field(None,description="Todo描述")

class TodoCreate(TodoBase):
    """创建代办事项模型,复用title和description字段"""
    pass

class TodoUpdate(TodoBase):
    "创建代办事项模型，"
    title : Optional[str] = Field(None,min_length=1,description="Todo标题")
    description : Optional[str] = Field(None,description="Todo描述")
    completed : Optional[bool] = Field(False,description="Todo完成状态")


class TodoResponse(TodoBase):
    """返回代办事项模型"""
    id : str
    completed : bool = Field(False,description="Todo完成状态")
