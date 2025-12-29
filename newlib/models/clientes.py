from database import create_connection


def listar_clientes():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, nome, email, telefone FROM clientes ORDER BY id ASC"
    )
    clientes = cur.fetchall()

    print("\n=== LISTA DE CLIENTES ===\n")
    if not clientes:
        print("Nenhum cliente cadastrado.")
    else:
        for c in clientes:
            print(
                f"ID: {c[0]} | Nome: {c[1]} | Email: {c[2] or '-'} | Telefone: {c[3]}"
            )
    print("\n-------------------------\n")

    conn.close()
