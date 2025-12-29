from pydantic import BaseModel

class VendaCreate(BaseModel):
    id_cliente: int
    id_produto: int
    quantidade: int
    data_venda: str
