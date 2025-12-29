from fastapi import APIRouter, HTTPException
from schemas.reservas import ReservaCreate
from database import get_connection

router = APIRouter(prefix="/reservas", tags=["Reservas"])

@router.get("/")
def listar():
    c = get_connection()
    r = c.execute("SELECT * FROM reservas").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.post("/")
def criar(d: ReservaCreate):
    c = get_connection()
    row = c.execute("SELECT status FROM livros WHERE id=?", (d.id_livro,)).fetchone()
    if not row:
        c.close()
        raise HTTPException(404, "Livro não encontrado")
    if row[0] == "Disponível":
        c.close()
        raise HTTPException(400, "Livro está disponível, não é necessário reservar")
    c.execute("INSERT INTO reservas(id_usuario,id_livro,ativa) VALUES (?,?,1)",
              (d.id_usuario, d.id_livro))
    c.commit()
    c.close()
    return {"message": "Reserva criada"}

@router.put("/cancelar/{id}")
def cancelar(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("UPDATE reservas SET ativa=0 WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404, "Reserva não encontrada")
    c.close()
    return {"message": "Reserva cancelada"}

@router.delete("/{id}")
def remover(id: int):
    c = get_connection()
    cur = c.cursor()
    cur.execute("DELETE FROM reservas WHERE id=?", (id,))
    c.commit()
    if cur.rowcount == 0:
        raise HTTPException(404,"Reserva não encontrada")
    c.close()
    return {"message": "Reserva removida"}
