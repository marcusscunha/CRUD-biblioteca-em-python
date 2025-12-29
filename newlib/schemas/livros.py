from pydantic import BaseModel

class LivroCreate(BaseModel):
    titulo: str
    autor: str
    ano: int
    categoria: str

class LivroUpdate(BaseModel):
    titulo: str
    autor: str
    ano: int
    categoria: str
    status: str
