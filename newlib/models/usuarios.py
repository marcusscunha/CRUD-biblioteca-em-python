from database import create_connection


def listar_usuarios():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, nome, email FROM usuarios ORDER BY id ASC")
    usuarios = cur.fetchall()

    print("\n=== LISTA DE USUÁRIOS ===\n")
    if not usuarios:
        print("Nenhum usuário cadastrado.")
    else:
        for user in usuarios:
            print(f"ID: {user[0]} | Nome: {user[1]} | Email: {user[2]}")
    print("\n--------------------------\n")

    conn.close()


def cadastrar_usuario(nome: str, email: str, senha: str):
    if not nome or not email or not senha:
        print("Campos obrigatórios não informados!")
        return False

    conn = create_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)",
            (nome, email, senha)
        )
        conn.commit()
        print("Usuário cadastrado com sucesso!")
        return True
    except Exception as e:
        print("Erro ao cadastrar usuário:", e)
        return False
    finally:
        conn.close()


def alterar_usuario(id_usuario: int, nome: str, email: str, senha: str):
    conn = create_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            '''
            UPDATE usuarios
            SET nome = ?, email = ?, senha = ?
            WHERE id = ?
            ''',
            (nome, email, senha, id_usuario)
        )
        conn.commit()
        print("Usuário atualizado com sucesso!")
        return True
    except Exception as e:
        print("Erro ao atualizar usuário:", e)
        return False
    finally:
        conn.close()


def remover_usuario(id_usuario: int):
    conn = create_connection()
    cur = conn.cursor()

    try:
        cur.execute("DELETE FROM usuarios WHERE id = ?", (id_usuario,))
        conn.commit()
        print("Usuário removido com sucesso!")
        return True
    except Exception as e:
        print("Erro ao remover usuário:", e)
        return False
    finally:
        conn.close()
