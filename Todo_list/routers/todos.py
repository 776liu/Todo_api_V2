from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from ..models.todo import TodoCreate, TodoResponse, TodoUpdate
from ..db_models import Todo
from ..database import SessionLocal
from typing import List, Optional
from sqlalchemy import or_

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=TodoResponse, status_code=201)
async def create_todo(todo: TodoCreate, db: Session = Depends(get_db)): # Depends(get_db)：注入数据库会话
    """创建代办事项"""
    db_todo = Todo(
        title=todo.title,
        description=todo.description,
        completed=False
    )
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    
    return TodoResponse(
        id=str(db_todo.id),
        title=db_todo.title,
        description=db_todo.description,
        completed=db_todo.completed
    )


# 动态构建查询链
@router.get("/", response_model=List[TodoResponse])
async def get_todos(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0, description="跳过记录数"),
    limit: int = Query(10, ge=1, le=100, description="返回记录数"),
    keyword: Optional[str] = Query(None, description="搜索关键词"),
    completed: Optional[bool] = Query(None, description="完成状态筛选")
):
    """获取所有代办事项（支持搜索、筛选、分页）"""
    query = db.query(Todo)
    
    if keyword:
        query = query.where(
            or_(
                Todo.title.contains(keyword),
                Todo.description.contains(keyword)
            )
        )
    
    if completed is not None:
        query = query.where(Todo.completed == completed)

    # sql的函数，跳过和限制返回的记录数
    todos = query.offset(skip).limit(limit).all()
    
    return [
        TodoResponse(
            id=str(todo.id),
            title=todo.title,
            description=todo.description,
            completed=todo.completed
        )
        for todo in todos
    ]

@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: str, db: Session = Depends(get_db)):
    """获取单个代办事项"""
    todo = db.query(Todo).where(Todo.id == int(todo_id)).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return TodoResponse(
        id=str(todo.id),
        title=todo.title,
        description=todo.description,
        completed=todo.completed
    )


@router.put("/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: str, todo_update: TodoUpdate, db: Session = Depends(get_db)):
    """更新代办事项"""
    todo = db.query(Todo).where(Todo.id == int(todo_id)).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    if todo_update.title is not None:
        todo.title = todo_update.title
    if todo_update.description is not None:
        todo.description = todo_update.description
    if todo_update.completed is not None:
        todo.completed = todo_update.completed

    db.commit()
    db.refresh(todo)
    
    return TodoResponse(
        id=str(todo.id),
        title=todo.title,
        description=todo.description,
        completed=todo.completed
    )

@router.delete("/{todo_id}")
async def delete_todo(todo_id: str, db: Session = Depends(get_db)):
    """删除代办事项"""
    todo = db.query(Todo).where(Todo.id == int(todo_id)).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"message": "Todo deleted successfully"}














