from database import create_connection


def relatorio_emprestimos_ativos():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        '''
        SELECT e.id, u.nome, l.titulo, e.data_emprestimo
        FROM emprestimos e
        JOIN usuarios u ON e.id_usuario = u.id
        JOIN livros l ON e.id_livro = l.id
        WHERE e.devolvido = 0
        ORDER BY e.id ASC
        '''
    )
    emprestimos = cur.fetchall()

    print("\n=== RELATÓRIO - EMPRÉSTIMOS ATIVOS ===\n")
    if not emprestimos:
        print("Nenhum empréstimo ativo.")
    else:
        for e in emprestimos:
            print(
                f"ID: {e[0]} | Usuário: {e[1]} | Livro: {e[2]} | Empréstimo: {e[3]}"
            )
    print("\n-------------------------------------\n")

    conn.close()


def relatorio_reservas_ativas():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        '''
        SELECT r.id, u.nome, l.titulo
        FROM reservas r
        JOIN usuarios u ON r.id_usuario = u.id
        JOIN livros l ON r.id_livro = l.id
        WHERE r.ativa = 1
        ORDER BY r.id ASC
        '''
    )
    reservas = cur.fetchall()

    print("\n=== RELATÓRIO - RESERVAS ATIVAS ===\n")
    if not reservas:
        print("Nenhuma reserva ativa.")
    else:
        for r in reservas:
            print(
                f"ID: {r[0]} | Usuário: {r[1]} | Livro: {r[2]}"
            )
    print("\n-----------------------------------\n")

    conn.close()
