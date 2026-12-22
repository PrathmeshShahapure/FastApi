
from fastapi import FastAPI

from  .database import engine
from models.base import Base
from models import user, todo
from routers import auth

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)

@app.get("/")
def home():
    return {"message":"Todo api is running "}