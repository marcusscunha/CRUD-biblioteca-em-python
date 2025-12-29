from database import get_connection

def login(email: str, senha: str):
    if not email or not senha:
        return None
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM usuarios WHERE email = ? AND senha = ?",
        (email, senha)
    )
    row = cur.fetchone()
    conn.close()
    return row[0] if row else None
