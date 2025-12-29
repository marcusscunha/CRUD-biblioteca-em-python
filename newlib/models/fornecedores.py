from database import create_connection


def listar_fornecedores():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, nome, contato, telefone FROM fornecedores ORDER BY id ASC"
    )
    fornecedores = cur.fetchall()

    print("\n=== LISTA DE FORNECEDORES ===\n")
    if not fornecedores:
        print("Nenhum fornecedor cadastrado.")
    else:
        for f in fornecedores:
            print(
                f"ID: {f[0]} | Nome: {f[1]} | Contato: {f[2] or '-'} | Telefone: {f[3] or '-'}"
            )
    print("\n-----------------------------\n")

    conn.close()
