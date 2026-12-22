from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String,ForeignKey
from .base import Base


class Todo(Base):
    __tablename__="todos"
    id:Mapped[int]=mapped_column(primary_key=True,autoincrement=True)
    title:Mapped[str]=mapped_column(String(100),nullable=False)
    description:Mapped[str| None]=mapped_column(  String,nullable=True)
    completed:Mapped[bool]=mapped_column(default=False)
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"))
    user:Mapped[User]=relationship(back_populates="todos")