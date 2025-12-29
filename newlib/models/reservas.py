from database import create_connection


def listar_reservas():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        '''
        SELECT r.id, u.nome, l.titulo, r.ativa
        FROM reservas r
        JOIN usuarios u ON r.id_usuario = u.id
        JOIN livros l ON r.id_livro = l.id
        ORDER BY r.id ASC
        '''
    )
    reservas = cur.fetchall()

    print("\n=== LISTA DE RESERVAS ===\n")
    if not reservas:
        print("Nenhuma reserva registrada.")
    else:
        for r in reservas:
            status = "Ativa" if r[3] else "Inativa"
            print(
                f"ID: {r[0]} | Usuário: {r[1]} | Livro: {r[2]} | Status: {status}"
            )
    print("\n-------------------------\n")

    conn.close()
