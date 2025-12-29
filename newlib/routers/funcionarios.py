from fastapi import APIRouter, HTTPException
from schemas.funcionarios import FuncionarioCreate, FuncionarioUpdate
from database import get_connection

router = APIRouter(prefix="/funcionarios", tags=["Funcionários"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM funcionarios").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: FuncionarioCreate):
    c = get_connection()
    c.execute("INSERT INTO funcionarios(nome,cargo,salario,email) VALUES (?,?,?,?)",
              (d.nome, d.cargo, d.salario, d.email))
    c.commit()
    c.close()
    return {"message": "Funcionário criado"}

@router.put("/{id}")
def atualizar(id: int, d: FuncionarioUpdate):
    c = get_connection()
    cur = c.cursor()
    cur.execute("UPDATE funcionarios SET nome=?,cargo=?,salario=?,email=? WHERE id=?",
                (d.nome, d.cargo, d.salario, d.email, id))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Funcionário não encontrado")
    c.close()
    return {"message": "Funcionário atualizado"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM funcionarios WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Funcionário não encontrado")
    c.close()
    return {"message": "Funcionário removido"}
