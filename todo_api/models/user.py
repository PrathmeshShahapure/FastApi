from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String
from .base import Base


class User(Base):
    __tablename__="users"
    id:Mapped[int]= mapped_column(primary_key=True, autoincrement=True)
    username:Mapped[str]=mapped_column(String(50) ,nullable=False)
    email:Mapped[str]=mapped_column(String(50),unique=True,nullable=False)
    hashed_password:Mapped[str]=mapped_column(String(255),nullable=False)
    todos: Mapped[list["Todo"]] = relationship(back_populates="user")
