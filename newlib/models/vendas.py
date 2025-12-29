from database import create_connection


def listar_vendas():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        '''
        SELECT v.id, c.nome, l.titulo, v.quantidade, v.data_venda
        FROM vendas v
        JOIN clientes c ON v.id_cliente = c.id
        JOIN livros l ON v.id_produto = l.id
        ORDER BY v.id ASC
        '''
    )
    vendas = cur.fetchall()

    print("\n=== LISTA DE VENDAS ===\n")
    if not vendas:
        print("Nenhuma venda registrado.")
    else:
        for v in vendas:
            print(
                f"ID: {v[0]} | Cliente: {v[1]} | Produto: {v[2]} | Quantidade: {v[3]} | Data: {v[4]}"
            )
    print("\n-----------------------\n")

    conn.close()
