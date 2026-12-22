from fastapi import APIRouter, Depends, status,HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from models.todo import Todo
from models.user import User
from schemas.todo import TodoCreate, TodoResponse
from dependencies.auth import get_current_user

router = APIRouter(prefix="/todos",tags=["Todos"])

@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
def create_todo(todo_data:TodoCreate,db:Session=Depends(get_db),current_user: User = Depends(get_current_user)):
    print(current_user.id)
    new_todo = Todo(title=todo_data.title,description=todo_data.description,user_id=current_user.id)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@router.get("/", response_model=list[TodoResponse])
def get_todos(db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    lists=db.query(Todo).filter(Todo.user_id == current_user.id).all()
    return lists

@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int,todo_data: TodoCreate,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):

    existing_todo = db.query(Todo).filter(Todo.id == todo_id, Todo.user_id == current_user.id).first()

    if not existing_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    existing_todo.title = todo_data.title
    existing_todo.description = todo_data.description

    db.commit()
    db.refresh(existing_todo)

    return existing_todo

@router.delete("/{todo_id}")
def delete_todo(todo_id: int,db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):

    existing_todo = db.query(Todo).filter(
        Todo.id == todo_id,
        Todo.user_id == current_user.id).first()

    if not existing_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found"
        )

    db.delete(existing_todo)
    db.commit()

    return {
        "message": "Todo deleted successfully"
    }