import os
from dotenv import load_dotenv
from fastapi import Depends,HTTPException,status,Header
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from app.database import get_db
from models.user import User 

load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))


def get_current_user(authorization:str=Header(default=None),  db: Session = Depends(get_db)):
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Authorization header missing",headers={"WWW-Authenticate": "Bearer"})

    scheme, token = authorization.split(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid authorization header format")

    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid or expired token")

    user_id = int(payload.get("sub"))

    if user_id is None: 
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token payload")

    current_user = db.query(User).filter( User.id == user_id).first()

    if not current_user:
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="User not found"
    )

    return current_user

