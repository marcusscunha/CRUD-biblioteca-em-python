from fastapi import APIRouter, HTTPException
from schemas.clientes import ClienteCreate, ClienteUpdate
from database import get_connection

router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM clientes").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: ClienteCreate):
    c = get_connection()
    c.execute("INSERT INTO clientes(nome,email,telefone) VALUES (?,?,?)",
              (d.nome, d.email, d.telefone))
    c.commit()
    c.close()
    return {"message": "Cliente criado"}

@router.put("/{id}")
def atualizar(id: int, d: ClienteUpdate):
    c = get_connection()
    cur = c.cursor()
    cur.execute("UPDATE clientes SET nome=?,email=?,telefone=? WHERE id=?",
                (d.nome, d.email, d.telefone, id))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Cliente não encontrado")
    c.close()
    return {"message": "Cliente atualizado"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM clientes WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Cliente não encontrado")
    c.close()
    return {"message": "Cliente removido"}
