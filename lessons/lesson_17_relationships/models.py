from sqlalchemy import String,ForeignKey
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,relationship 

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__="users"

    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(100))

    todos: Mapped[list["Todo"] ]=relationship(back_populates="owner")
    
class Todo(Base):
    __tablename__="todos"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"))

    owner:Mapped["User"]=relationship(back_populates="todos")

