from pydantic import BaseModel

class FornecedorCreate(BaseModel):
    nome: str
    contato: str | None = None
    telefone: str | None = None

class FornecedorUpdate(BaseModel):
    nome: str
    contato: str | None = None
    telefone: str | None = None
