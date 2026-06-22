from pydantic import BaseModel, EmailStr

class UsuarioSchema(BaseModel):
    nome: str
    email: EmailStr
    senha: str
    