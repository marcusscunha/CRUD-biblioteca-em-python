from database import create_connection


def listar_livros():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, titulo, autor, ano, categoria, status FROM livros ORDER BY id ASC"
    )
    livros = cur.fetchall()

    print("\n=== LISTA DE LIVROS ===\n")
    if not livros:
        print("Nenhum livro cadastrado.")
    else:
        for l in livros:
            print(
                f"ID: {l[0]} | Título: {l[1]} | Autor: {l[2]} | Ano: {l[3]} | Categoria: {l[4]} | Status: {l[5]}"
            )
    print("\n------------------------\n")

    conn.close()
