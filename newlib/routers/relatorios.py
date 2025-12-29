from fastapi import APIRouter
from database import get_connection

router = APIRouter(prefix="/relatorios", tags=["Relatórios"])

@router.get("/emprestimos_ativos")
def emprestimos_ativos():
    c = get_connection()
    r = c.execute("SELECT * FROM emprestimos WHERE devolvido=0").fetchall()
    c.close()
    return [dict(i) for i in r]

@router.get("/reservas_ativas")
def reservas_ativas():
    c = get_connection()
    r = c.execute("SELECT * FROM reservas WHERE ativa=1").fetchall()
    c.close()
    return [dict(i) for i in r]
