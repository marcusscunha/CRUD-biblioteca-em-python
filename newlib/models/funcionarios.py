from database import create_connection


def listar_funcionarios():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, nome, cargo, salario, email FROM funcionarios ORDER BY id ASC"
    )
    funcionarios = cur.fetchall()

    print("\n=== LISTA DE FUNCIONÁRIOS ===\n")
    if not funcionarios:
        print("Nenhum funcionário cadastrado.")
    else:
        for f in funcionarios:
            print(
                f"ID: {f[0]} | Nome: {f[1]} | Cargo: {f[2]} | Salário: {f[3]} | Email: {f[4] or '-'}"
            )
    print("\n-----------------------------\n")

    conn.close()
