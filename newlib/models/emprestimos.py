from database import create_connection


def listar_emprestimos():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        '''
        SELECT e.id, u.nome, l.titulo, e.data_emprestimo, e.data_devolucao, e.devolvido
        FROM emprestimos e
        JOIN usuarios u ON e.id_usuario = u.id
        JOIN livros l ON e.id_livro = l.id
        ORDER BY e.id ASC
        '''
    )
    emprestimos = cur.fetchall()

    print("\n=== LISTA DE EMPRÉSTIMOS ===\n")
    if not emprestimos:
        print("Nenhum empréstimo registrado.")
    else:
        for e in emprestimos:
            status_dev = "Devolvido" if e[5] else "Em aberto"
            print(
                f"ID: {e[0]} | Usuário: {e[1]} | Livro: {e[2]} | Empréstimo: {e[3]} | Devolução: {e[4] or '-'} | Status: {status_dev}"
            )
    print("\n----------------------------\n")

    conn.close()
