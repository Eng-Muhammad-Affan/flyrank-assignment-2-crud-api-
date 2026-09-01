from pydantic import BaseModel

class CreateTaskSchema(BaseModel):
    title:str
    description:str
    due_date:str
    completed:bool