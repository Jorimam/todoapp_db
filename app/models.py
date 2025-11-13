from datetime import datetime
from pydantic import BaseModel
from datetime import datetime


class User(BaseModel):
    username:str 
    email:str 
    password: str 

class Usercreate(User):
    id:int 
    created_at:datetime  
    updated_at:datetime 


class Todos(BaseModel):
    user_id:int
    title:str
    description:str 
class TodosCreate(Todos):
    id:int 
    created_at:datetime 
    updated_at:datetime