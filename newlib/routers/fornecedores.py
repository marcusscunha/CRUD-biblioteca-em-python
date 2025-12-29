from fastapi import APIRouter, HTTPException
from schemas.fornecedores import FornecedorCreate, FornecedorUpdate
from database import get_connection

router = APIRouter(prefix="/fornecedores", tags=["Fornecedores"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM fornecedores").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: FornecedorCreate):
    c = get_connection()
    c.execute("INSERT INTO fornecedores(nome,contato,telefone) VALUES (?,?,?)",
              (d.nome, d.contato, d.telefone))
    c.commit()
    c.close()
    return {"message": "Fornecedor criado"}

@router.put("/{id}")
def atualizar(id: int, d: FornecedorUpdate):
    c = get_connection()
    cur = c.cursor()
    cur.execute("UPDATE fornecedores SET nome=?,contato=?,telefone=? WHERE id=?",
                (d.nome, d.contato, d.telefone, id))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Fornecedor não encontrado")
    c.close()
    return {"message": "Fornecedor atualizado"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM fornecedores WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Fornecedor não encontrado")
    c.close()
    return {"message": "Fornecedor removido"}
