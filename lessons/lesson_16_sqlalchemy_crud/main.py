from fastapi import FastAPI,Depends,status, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from lessons.lesson_16_sqlalchemy_crud.database import engine, get_db
from lessons.lesson_16_sqlalchemy_crud.models import Base, Users

app=FastAPI()

Base.metadata.create_all(bind=engine)


class UserCreate(BaseModel):
    name: str
    email: str

class UserUpdate(BaseModel):
    name: str
    email: str

@app.post('/users',status_code=status.HTTP_201_CREATED)
def create_user(user:UserCreate ,db:Session=Depends(get_db)):
    new_user = Users(
    name=user.name,
    email=user.email
)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return    {
        "id": new_user.id,
        "name": new_user.name,
        "email": new_user.email
    }

@app.get('/',status_code=status.HTTP_200_OK)
def get_users(db:Session=Depends(get_db)):
    users=db.query(Users).all()
    return [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
        for user in users
    ]

@app.get('/users/{user_id}',status_code=status.HTTP_200_OK)
def get_user_by_id(user_id:int,db:Session=Depends(get_db)):

    user=db.query(Users).filter(Users.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404,detail="User not found")
    
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }    


@app.put("/users/{user_id}",status_code=status.HTTP_200_OK)
def update_user(user_id: int,user_data:UserUpdate,db:Session=Depends(get_db)):

    user = db.query(Users).filter(user_id==Users.id).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.name = user_data.name
    user.email = user_data.email

    db.commit()
    db.refresh(user)

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }

@app.delete("/users/{user_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id:int,db:Session=Depends(get_db)):
    is_real_user = db.query(Users).filter(user_id==Users.id).first()

    
    if is_real_user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    db.delete(is_real_user)
    db.commit()