from database import create_connection

def login(email: str, senha: str):
    """Retorna o id do usuário se email/senha forem válidos, senão None."""
    if not email or not senha:
        return None

    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id FROM usuarios WHERE email = ? AND senha = ?",
        (email, senha)
    )
    row = cur.fetchone()
    conn.close()

    if row:
        return row[0]
    return None
