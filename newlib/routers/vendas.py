from fastapi import APIRouter, HTTPException
from schemas.vendas import VendaCreate
from database import get_connection

router = APIRouter(prefix="/vendas", tags=["Vendas"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM vendas").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: VendaCreate):
    c = get_connection()
    c.execute(
        "INSERT INTO vendas(id_cliente,id_produto,quantidade,data_venda) VALUES (?,?,?,?)",
        (d.id_cliente, d.id_produto, d.quantidade, d.data_venda)
    )
    c.execute("UPDATE livros SET status='Indisponível' WHERE id=?", (d.id_produto,))
    c.commit()
    c.close()
    return {"message": "Venda registrada"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM vendas WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Venda não encontrada")
    c.close()
    return {"message": "Venda removida"}
