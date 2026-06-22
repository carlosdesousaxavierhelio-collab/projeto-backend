from pydantic import BaseModel, EmailStr

class Estudantecreate(BaseModel):
    nome: str
    email: EmailStr
    idade: int

class estudanteupdate(BaseModel):
    nome: str 
    email: EmailStr
    idade: int

class estudanteresponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    idade: int

class Config:
    from_attributes = True

    