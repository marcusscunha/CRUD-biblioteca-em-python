from pydantic import BaseModel

class ReservaCreate(BaseModel):
    id_usuario: int
    id_livro: int
