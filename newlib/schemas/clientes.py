from pydantic import BaseModel

class ClienteCreate(BaseModel):
    nome: str
    email: str | None = None
    telefone: str

class ClienteUpdate(BaseModel):
    nome: str
    email: str | None = None
    telefone: str
