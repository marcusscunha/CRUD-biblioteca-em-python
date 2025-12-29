from fastapi import APIRouter, HTTPException
from schemas.usuarios import UsuarioCreate, UsuarioUpdate
from database import get_connection

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM usuarios").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: UsuarioCreate):
    c = get_connection()
    try:
        c.execute("INSERT INTO usuarios(nome,email,senha) VALUES (?,?,?)",
                  (d.nome, d.email, d.senha))
        c.commit()
        return {"message": "Usuário criado"}
    except Exception:
        raise HTTPException(400, "Email já cadastrado")
    finally:
        c.close()

@router.put("/{id}")
def atualizar(id: int, d: UsuarioUpdate):
    c = get_connection()
    cur = c.cursor()
    cur.execute("UPDATE usuarios SET nome=?,email=?,senha=? WHERE id=?",
                (d.nome, d.email, d.senha, id))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Usuário não encontrado")
    c.close()
    return {"message": "Usuário atualizado"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM usuarios WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Usuário não encontrado")
    c.close()
    return {"message": "Usuário removido"}
