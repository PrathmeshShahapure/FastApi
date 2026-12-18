from fastapi import FastAPI,Depends
from lessons.lesson_14_sqlalchemy.database import engine,SessionLocal,get_db
from sqlalchemy.orm import Session
from lessons.lesson_14_sqlalchemy.models import Base

app=FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def getdata():
    db=SessionLocal()
    try:
        return {"message": "Database session created"}
    finally:
        db.close()

# imp
@app.get('/check_db')
def db_check(db:Session = Depends(get_db)):
        return {"message": "Database session working"}