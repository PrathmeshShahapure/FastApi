from fastapi import FastAPI
from lessons.lesson_14_sqlalchemy.database import engine,SessionLocal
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