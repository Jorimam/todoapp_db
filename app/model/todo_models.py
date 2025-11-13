from pydantic import BaseModel
from datetime import datetime
from sqlmodel import SQLModel, Field 

class Todo(BaseModel):
    title:str
    description:str 

class TodoResponde(Todo):
    id:int 
    created_at:datetime
    updated_at:datetime 