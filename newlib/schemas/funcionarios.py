from pydantic import BaseModel

class FuncionarioCreate(BaseModel):
    nome: str
    cargo: str
    salario: float
    email: str | None = None

class FuncionarioUpdate(BaseModel):
    nome: str
    cargo: str
    salario: float
    email: str | None = None
