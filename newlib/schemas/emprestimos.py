from pydantic import BaseModel

class EmprestimoCreate(BaseModel):
    id_usuario: int
    id_livro: int
    data_emprestimo: str

class DevolucaoUpdate(BaseModel):
    data_devolucao: str
