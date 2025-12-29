from fastapi import APIRouter, HTTPException
from schemas.emprestimos import EmprestimoCreate, DevolucaoUpdate
from database import get_connection

router = APIRouter(prefix="/emprestimos", tags=["Empréstimos"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM emprestimos").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: EmprestimoCreate):
    c = get_connection()
    # checar status do livro
    row = c.execute("SELECT status FROM livros WHERE id=?", (d.id_livro,)).fetchone()
    if not row:
        c.close()
        raise HTTPException(404, "Livro não encontrado")
    if row[0] != "Disponível":
        c.close()
        raise HTTPException(400, "Livro indisponível")
    c.execute(
        "INSERT INTO emprestimos(id_usuario,id_livro,data_emprestimo,devolvido) VALUES (?,?,?,0)",
        (d.id_usuario, d.id_livro, d.data_emprestimo)
    )
    c.execute("UPDATE livros SET status='Indisponível' WHERE id=?", (d.id_livro,))
    c.commit()
    c.close()
    return {"message": "Empréstimo registrado"}

@router.put("/devolver/{id}")
def devolver(id: int, d: DevolucaoUpdate):
    c = get_connection()
    cur = c.cursor()
    row = cur.execute("SELECT id_livro FROM emprestimos WHERE id=? AND devolvido=0", (id,)).fetchone()
    if not row:
        c.close()
        raise HTTPException(404, "Empréstimo não encontrado ou já devolvido")
    id_livro = row[0]
    cur.execute("UPDATE emprestimos SET data_devolucao=?, devolvido=1 WHERE id=?",
                (d.data_devolucao, id))
    cur.execute("UPDATE livros SET status='Disponível' WHERE id=?", (id_livro,))
    c.commit()
    c.close()
    return {"message": "Devolução registrada"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM emprestimos WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Empréstimo não encontrado")
    c.close()
    return {"message": "Empréstimo removido"}
