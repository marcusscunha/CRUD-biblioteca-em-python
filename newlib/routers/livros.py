from fastapi import APIRouter, HTTPException
from schemas.livros import LivroCreate, LivroUpdate
from database import get_connection

router = APIRouter(prefix="/livros", tags=["Livros"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM livros").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: LivroCreate):
    c = get_connection()
    c.execute("INSERT INTO livros(titulo,autor,ano,categoria,status) VALUES (?,?,?,?,?)",
              (d.titulo, d.autor, d.ano, d.categoria, "Disponível"))
    c.commit()
    c.close()
    return {"message": "Livro criado"}

@router.put("/{id}")
def atualizar(id: int, d: LivroUpdate):
    c = get_connection()
    cur = c.cursor()
    cur.execute(
        "UPDATE livros SET titulo=?,autor=?,ano=?,categoria=?,status=? WHERE id=?",
        (d.titulo, d.autor, d.ano, d.categoria, d.status, id)
    )
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Livro não encontrado")
    c.close()
    return {"message": "Livro atualizado"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM livros WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Livro não encontrado")
    c.close()
    return {"message": "Livro removido"}
