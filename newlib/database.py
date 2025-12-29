import sqlite3

DB_NAME = "biblioteca.db"


def create_connection():
    """Cria e retorna uma conexão com o banco SQLite da aplicação."""
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def create_tables():
    """Cria as tabelas necessárias no banco, se ainda não existirem.
    Também garante um usuário administrador padrão para login.
    """
    conn = create_connection()
    cur = conn.cursor()

    # Usuários do sistema (para login e CRUD)
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL
        );
        '''
    )

    # Clientes
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT,
            telefone TEXT NOT NULL
        );
        '''
    )

    # Funcionários
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS funcionarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cargo TEXT NOT NULL,
            salario REAL NOT NULL,
            email TEXT
        );
        '''
    )

    # Fornecedores
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS fornecedores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            contato TEXT,
            telefone TEXT
        );
        '''
    )

    # Livros / Produtos
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            ano INTEGER NOT NULL,
            categoria TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Disponível'
        );
        '''
    )

    # Empréstimos
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS emprestimos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            id_livro INTEGER NOT NULL,
            data_emprestimo TEXT NOT NULL,
            data_devolucao TEXT,
            devolvido INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id),
            FOREIGN KEY (id_livro) REFERENCES livros(id)
        );
        '''
    )

    # Reservas
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS reservas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            id_livro INTEGER NOT NULL,
            ativa INTEGER NOT NULL DEFAULT 1,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id),
            FOREIGN KEY (id_livro) REFERENCES livros(id)
        );
        '''
    )

    # Vendas
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS vendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_cliente INTEGER NOT NULL,
            id_produto INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            data_venda TEXT NOT NULL,
            FOREIGN KEY (id_cliente) REFERENCES clientes(id),
            FOREIGN KEY (id_produto) REFERENCES livros(id)
        );
        '''
    )

    # Garante um usuário admin padrão se tabela estiver vazia
    cur.execute("SELECT COUNT(*) FROM usuarios;")
    total_usuarios = cur.fetchone()[0]
    if total_usuarios == 0:
        cur.execute(
            "INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)",
            ("Administrador", "admin@admin.com", "123")
        )
        print("Usuário padrão criado: email=admin@admin.com, senha=123")

    conn.commit()
    conn.close()
