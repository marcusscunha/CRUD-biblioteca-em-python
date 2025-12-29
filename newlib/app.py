import tkinter as tk
from tkinter import ttk, messagebox

from database import create_tables, create_connection
from utils.banco_visualizador import visualizar_tabela

from models.usuarios import (
    listar_usuarios, cadastrar_usuario, alterar_usuario, remover_usuario
)
from models.funcionarios import listar_funcionarios
from models.clientes import listar_clientes
from models.fornecedores import listar_fornecedores
from models.livros import listar_livros
from models.emprestimos import listar_emprestimos
from models.reservas import listar_reservas
from models.vendas import listar_vendas
from models.relatorios import relatorio_emprestimos_ativos, relatorio_reservas_ativas


class BibliotecaApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Biblioteca - CRUD em Janelas")
        self.geometry("1000x600")
        self.resizable(False, False)

        create_tables()

        self.menu_frame = ttk.Frame(self)
        self.menu_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        self.conteudo_frame = ttk.Frame(self)
        self.conteudo_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        ttk.Label(self.menu_frame, text="MENU", font=("Arial", 14, "bold")).pack(pady=10)

        self.create_buttons()
        self.show_welcome()

    def create_buttons(self):
        opcoes = [
            ("CRUD Usuários", self.janela_crud_usuarios),
            ("CRUD Funcionários", self.janela_crud_funcionarios),
            ("CRUD Clientes", self.janela_crud_clientes),
            ("CRUD Fornecedores", self.janela_crud_fornecedores),
            ("CRUD Livros", self.janela_crud_livros),
            ("CRUD Empréstimos", self.janela_crud_emprestimos),
            ("CRUD Reservas", self.janela_crud_reservas),
            ("CRUD Vendas", self.janela_crud_vendas),
            ("-", None),
            ("Listar Usuários", lambda: self.executar(listar_usuarios)),
            ("Listar Funcionários", lambda: self.executar(listar_funcionarios)),
            ("Listar Clientes", lambda: self.executar(listar_clientes)),
            ("Listar Fornecedores", lambda: self.executar(listar_fornecedores)),
            ("Listar Livros", lambda: self.executar(listar_livros)),
            ("Listar Empréstimos", lambda: self.executar(listar_emprestimos)),
            ("Listar Reservas", lambda: self.executar(listar_reservas)),
            ("Listar Vendas", lambda: self.executar(listar_vendas)),
            ("Rel. Empréstimos Ativos", lambda: self.executar(relatorio_emprestimos_ativos)),
            ("Rel. Reservas Ativas", lambda: self.executar(relatorio_reservas_ativas)),
            ("Visualizar tabela", self.visualizar_banco),
            ("Sair", self.destroy)
        ]

        for texto, comando in opcoes:
            if texto == "-":
                ttk.Separator(self.menu_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
            else:
                ttk.Button(self.menu_frame, text=texto, command=comando).pack(fill=tk.X, pady=3)

    def executar(self, funcao):
        self.limpar_conteudo()
        output = tk.Text(self.conteudo_frame, width=100, height=30)
        output.pack()

        try:
            from io import StringIO
            import sys

            buffer = StringIO()
            old_stdout = sys.stdout
            sys.stdout = buffer

            funcao()

            sys.stdout = old_stdout
            saida = buffer.getvalue()
            output.insert(tk.END, saida)
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    def show_welcome(self):
        self.limpar_conteudo()
        ttk.Label(
            self.conteudo_frame,
            text="Bem-vindo ao Sistema de Biblioteca",
            font=("Arial", 18, "bold")
        ).pack(pady=30)
        ttk.Label(
            self.conteudo_frame,
            text="Use o menu à esquerda para abrir os CRUDs em janelas separadas.",
            font=("Arial", 12)
        ).pack()

    def limpar_conteudo(self):
        for widget in self.conteudo_frame.winfo_children():
            widget.destroy()

    def visualizar_banco(self):
        self.limpar_conteudo()
        ttk.Label(self.conteudo_frame, text="Nome da tabela:").pack(pady=5)
        entry = ttk.Entry(self.conteudo_frame, width=30)
        entry.pack()
        ttk.Button(
            self.conteudo_frame,
            text="Visualizar",
            command=lambda: visualizar_tabela(entry.get())
        ).pack(pady=10)

    # ---------------- JANELAS CRUD ----------------

    def janela_crud_usuarios(self):
        win = tk.Toplevel(self)
        win.title("CRUD Usuários")
        win.geometry("800x500")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Usuários", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=4, pady=10)

        ttk.Label(frame, text="Nome:").grid(row=1, column=0, sticky="e")
        entry_nome = ttk.Entry(frame, width=30)
        entry_nome.grid(row=1, column=1)

        ttk.Label(frame, text="Email:").grid(row=2, column=0, sticky="e")
        entry_email = ttk.Entry(frame, width=30)
        entry_email.grid(row=2, column=1)

        ttk.Label(frame, text="Senha:").grid(row=3, column=0, sticky="e")
        entry_senha = ttk.Entry(frame, width=30, show="*")
        entry_senha.grid(row=3, column=1)

        tree = ttk.Treeview(frame, columns=("ID", "Nome", "Email"), show="headings", height=12)
        tree.grid(row=5, column=0, columnspan=4, pady=15, sticky="nsew")

        frame.rowconfigure(5, weight=1)
        frame.columnconfigure(3, weight=1)

        for col in ("ID", "Nome", "Email"):
            tree.heading(col, text=col)
            tree.column(col, width=200)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute("SELECT id, nome, email FROM usuarios ORDER BY id ASC")
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_nome.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            entry_senha.delete(0, tk.END)

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, nome, email = tree.item(item)['values']
                entry_nome.delete(0, tk.END)
                entry_nome.insert(0, nome)
                entry_email.delete(0, tk.END)
                entry_email.insert(0, email)
                entry_senha.delete(0, tk.END)

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            if cadastrar_usuario(entry_nome.get(), entry_email.get(), entry_senha.get()):
                preencher_tree()
                limpar_campos()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um usuário.")
                return
            id_usuario = tree.item(item)['values'][0]
            if alterar_usuario(id_usuario, entry_nome.get(), entry_email.get(), entry_senha.get()):
                preencher_tree()
                limpar_campos()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um usuário.")
                return
            id_usuario = tree.item(item)['values'][0]
            if messagebox.askyesno("Confirmar", "Deseja realmente remover o usuário?"):
                if remover_usuario(id_usuario):
                    preencher_tree()
                    limpar_campos()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=4, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=4, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=4, column=3, pady=5)

    def janela_crud_funcionarios(self):
        win = tk.Toplevel(self)
        win.title("CRUD Funcionários")
        win.geometry("900x550")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Funcionários", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=5, pady=10)

        ttk.Label(frame, text="Nome:").grid(row=1, column=0, sticky="e")
        entry_nome = ttk.Entry(frame, width=30)
        entry_nome.grid(row=1, column=1)

        ttk.Label(frame, text="Cargo:").grid(row=2, column=0, sticky="e")
        entry_cargo = ttk.Entry(frame, width=30)
        entry_cargo.grid(row=2, column=1)

        ttk.Label(frame, text="Salário:").grid(row=3, column=0, sticky="e")
        entry_salario = ttk.Entry(frame, width=30)
        entry_salario.grid(row=3, column=1)

        ttk.Label(frame, text="Email:").grid(row=4, column=0, sticky="e")
        entry_email = ttk.Entry(frame, width=30)
        entry_email.grid(row=4, column=1)

        cols = ("ID", "Nome", "Cargo", "Salário", "Email")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        tree.grid(row=6, column=0, columnspan=5, pady=15, sticky="nsew")

        frame.rowconfigure(6, weight=1)
        frame.columnconfigure(4, weight=1)

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute("SELECT id, nome, cargo, salario, email FROM funcionarios ORDER BY id ASC")
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_nome.delete(0, tk.END)
            entry_cargo.delete(0, tk.END)
            entry_salario.delete(0, tk.END)
            entry_email.delete(0, tk.END)

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, nome, cargo, salario, email = tree.item(item)['values']
                entry_nome.delete(0, tk.END)
                entry_nome.insert(0, nome)
                entry_cargo.delete(0, tk.END)
                entry_cargo.insert(0, cargo)
                entry_salario.delete(0, tk.END)
                entry_salario.insert(0, salario)
                entry_email.delete(0, tk.END)
                entry_email.insert(0, email or "")

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            try:
                salario = float(entry_salario.get())
            except ValueError:
                messagebox.showerror("Erro", "Salário inválido.")
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "INSERT INTO funcionarios (nome, cargo, salario, email) VALUES (?, ?, ?, ?)",
                    (entry_nome.get(), entry_cargo.get(), salario, entry_email.get() or None)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Funcionário cadastrado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar funcionário: {e}")
            finally:
                conn.close()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um funcionário.")
                return
            try:
                salario = float(entry_salario.get())
            except ValueError:
                messagebox.showerror("Erro", "Salário inválido.")
                return
            id_func = tree.item(item)['values'][0]
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "UPDATE funcionarios SET nome=?, cargo=?, salario=?, email=? WHERE id=?",
                    (entry_nome.get(), entry_cargo.get(), salario, entry_email.get() or None, id_func)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Funcionário atualizado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar funcionário: {e}")
            finally:
                conn.close()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um funcionário.")
                return
            id_func = tree.item(item)['values'][0]
            if not messagebox.askyesno("Confirmar", "Deseja realmente remover o funcionário?"):
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute("DELETE FROM funcionarios WHERE id=?", (id_func,))
                conn.commit()
                messagebox.showinfo("Sucesso", "Funcionário removido.")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao remover funcionário: {e}")
            finally:
                conn.close()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=5, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=5, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=5, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=5, column=3, pady=5)

    def janela_crud_clientes(self):
        win = tk.Toplevel(self)
        win.title("CRUD Clientes")
        win.geometry("850x520")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Clientes", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=5, pady=10)

        ttk.Label(frame, text="Nome:").grid(row=1, column=0, sticky="e")
        entry_nome = ttk.Entry(frame, width=30)
        entry_nome.grid(row=1, column=1)

        ttk.Label(frame, text="Email:").grid(row=2, column=0, sticky="e")
        entry_email = ttk.Entry(frame, width=30)
        entry_email.grid(row=2, column=1)

        ttk.Label(frame, text="Telefone:").grid(row=3, column=0, sticky="e")
        entry_telefone = ttk.Entry(frame, width=30)
        entry_telefone.grid(row=3, column=1)

        cols = ("ID", "Nome", "Email", "Telefone")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        tree.grid(row=5, column=0, columnspan=5, pady=15, sticky="nsew")

        frame.rowconfigure(5, weight=1)
        frame.columnconfigure(4, weight=1)

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=180)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute("SELECT id, nome, email, telefone FROM clientes ORDER BY id ASC")
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_nome.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            entry_telefone.delete(0, tk.END)

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, nome, email, telefone = tree.item(item)['values']
                entry_nome.delete(0, tk.END)
                entry_nome.insert(0, nome)
                entry_email.delete(0, tk.END)
                entry_email.insert(0, email or "")
                entry_telefone.delete(0, tk.END)
                entry_telefone.insert(0, telefone or "")

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
                    (entry_nome.get(), entry_email.get() or None, entry_telefone.get())
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar cliente: {e}")
            finally:
                conn.close()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um cliente.")
                return
            id_cliente = tree.item(item)['values'][0]
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "UPDATE clientes SET nome=?, email=?, telefone=? WHERE id=?",
                    (entry_nome.get(), entry_email.get() or None, entry_telefone.get(), id_cliente)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Cliente atualizado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar cliente: {e}")
            finally:
                conn.close()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um cliente.")
                return
            id_cliente = tree.item(item)['values'][0]
            if not messagebox.askyesno("Confirmar", "Deseja realmente remover o cliente?"):
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute("DELETE FROM clientes WHERE id=?", (id_cliente,))
                conn.commit()
                messagebox.showinfo("Sucesso", "Cliente removido.")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao remover cliente: {e}")
            finally:
                conn.close()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=4, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=4, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=4, column=3, pady=5)

    def janela_crud_fornecedores(self):
        win = tk.Toplevel(self)
        win.title("CRUD Fornecedores")
        win.geometry("850x520")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Fornecedores", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=5, pady=10)

        ttk.Label(frame, text="Nome:").grid(row=1, column=0, sticky="e")
        entry_nome = ttk.Entry(frame, width=30)
        entry_nome.grid(row=1, column=1)

        ttk.Label(frame, text="Contato:").grid(row=2, column=0, sticky="e")
        entry_contato = ttk.Entry(frame, width=30)
        entry_contato.grid(row=2, column=1)

        ttk.Label(frame, text="Telefone:").grid(row=3, column=0, sticky="e")
        entry_telefone = ttk.Entry(frame, width=30)
        entry_telefone.grid(row=3, column=1)

        cols = ("ID", "Nome", "Contato", "Telefone")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        tree.grid(row=5, column=0, columnspan=5, pady=15, sticky="nsew")

        frame.rowconfigure(5, weight=1)
        frame.columnconfigure(4, weight=1)

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=180)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute("SELECT id, nome, contato, telefone FROM fornecedores ORDER BY id ASC")
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_nome.delete(0, tk.END)
            entry_contato.delete(0, tk.END)
            entry_telefone.delete(0, tk.END)

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, nome, contato, telefone = tree.item(item)['values']
                entry_nome.delete(0, tk.END)
                entry_nome.insert(0, nome)
                entry_contato.delete(0, tk.END)
                entry_contato.insert(0, contato or "")
                entry_telefone.delete(0, tk.END)
                entry_telefone.insert(0, telefone or "")

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "INSERT INTO fornecedores (nome, contato, telefone) VALUES (?, ?, ?)",
                    (entry_nome.get(), entry_contato.get() or None, entry_telefone.get() or None)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Fornecedor cadastrado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar fornecedor: {e}")
            finally:
                conn.close()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um fornecedor.")
                return
            id_forn = tree.item(item)['values'][0]
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "UPDATE fornecedores SET nome=?, contato=?, telefone=? WHERE id=?",
                    (entry_nome.get(), entry_contato.get() or None, entry_telefone.get() or None, id_forn)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Fornecedor atualizado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar fornecedor: {e}")
            finally:
                conn.close()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um fornecedor.")
                return
            id_forn = tree.item(item)['values'][0]
            if not messagebox.askyesno("Confirmar", "Deseja realmente remover o fornecedor?"):
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute("DELETE FROM fornecedores WHERE id=?", (id_forn,))
                conn.commit()
                messagebox.showinfo("Sucesso", "Fornecedor removido.")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao remover fornecedor: {e}")
            finally:
                conn.close()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=4, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=4, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=4, column=3, pady=5)

    def janela_crud_livros(self):
        win = tk.Toplevel(self)
        win.title("CRUD Livros")
        win.geometry("950x550")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Livros", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=6, pady=10)

        ttk.Label(frame, text="Título:").grid(row=1, column=0, sticky="e")
        entry_titulo = ttk.Entry(frame, width=30)
        entry_titulo.grid(row=1, column=1)

        ttk.Label(frame, text="Autor:").grid(row=2, column=0, sticky="e")
        entry_autor = ttk.Entry(frame, width=30)
        entry_autor.grid(row=2, column=1)

        ttk.Label(frame, text="Ano:").grid(row=3, column=0, sticky="e")
        entry_ano = ttk.Entry(frame, width=30)
        entry_ano.grid(row=3, column=1)

        ttk.Label(frame, text="Categoria:").grid(row=1, column=2, sticky="e")
        entry_categoria = ttk.Entry(frame, width=30)
        entry_categoria.grid(row=1, column=3)

        ttk.Label(frame, text="Status:").grid(row=2, column=2, sticky="e")
        entry_status = ttk.Entry(frame, width=30)
        entry_status.grid(row=2, column=3)
        entry_status.insert(0, "Disponível")

        cols = ("ID", "Título", "Autor", "Ano", "Categoria", "Status")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        tree.grid(row=5, column=0, columnspan=6, pady=15, sticky="nsew")

        frame.rowconfigure(5, weight=1)
        frame.columnconfigure(5, weight=1)

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=140)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute("SELECT id, titulo, autor, ano, categoria, status FROM livros ORDER BY id ASC")
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_titulo.delete(0, tk.END)
            entry_autor.delete(0, tk.END)
            entry_ano.delete(0, tk.END)
            entry_categoria.delete(0, tk.END)
            entry_status.delete(0, tk.END)
            entry_status.insert(0, "Disponível")

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, titulo, autor, ano, categoria, status = tree.item(item)['values']
                entry_titulo.delete(0, tk.END)
                entry_titulo.insert(0, titulo)
                entry_autor.delete(0, tk.END)
                entry_autor.insert(0, autor)
                entry_ano.delete(0, tk.END)
                entry_ano.insert(0, ano)
                entry_categoria.delete(0, tk.END)
                entry_categoria.insert(0, categoria)
                entry_status.delete(0, tk.END)
                entry_status.insert(0, status)

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            try:
                ano = int(entry_ano.get())
            except ValueError:
                messagebox.showerror("Erro", "Ano inválido.")
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "INSERT INTO livros (titulo, autor, ano, categoria, status) VALUES (?, ?, ?, ?, ?)",
                    (entry_titulo.get(), entry_autor.get(), ano, entry_categoria.get(), entry_status.get())
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar livro: {e}")
            finally:
                conn.close()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um livro.")
                return
            try:
                ano = int(entry_ano.get())
            except ValueError:
                messagebox.showerror("Erro", "Ano inválido.")
                return
            id_livro = tree.item(item)['values'][0]
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "UPDATE livros SET titulo=?, autor=?, ano=?, categoria=?, status=? WHERE id=?",
                    (entry_titulo.get(), entry_autor.get(), ano, entry_categoria.get(), entry_status.get(), id_livro)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Livro atualizado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar livro: {e}")
            finally:
                conn.close()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um livro.")
                return
            id_livro = tree.item(item)['values'][0]
            if not messagebox.askyesno("Confirmar", "Deseja realmente remover o livro?"):
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute("DELETE FROM livros WHERE id=?", (id_livro,))
                conn.commit()
                messagebox.showinfo("Sucesso", "Livro removido.")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao remover livro: {e}")
            finally:
                conn.close()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=4, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=4, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=4, column=3, pady=5)

    def janela_crud_emprestimos(self):
        win = tk.Toplevel(self)
        win.title("CRUD Empréstimos")
        win.geometry("950x550")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Empréstimos", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=6, pady=10)

        ttk.Label(frame, text="ID Usuário:").grid(row=1, column=0, sticky="e")
        entry_id_usuario = ttk.Entry(frame, width=20)
        entry_id_usuario.grid(row=1, column=1)

        ttk.Label(frame, text="ID Livro:").grid(row=2, column=0, sticky="e")
        entry_id_livro = ttk.Entry(frame, width=20)
        entry_id_livro.grid(row=2, column=1)

        ttk.Label(frame, text="Data Empréstimo:").grid(row=3, column=0, sticky="e")
        entry_data_emp = ttk.Entry(frame, width=20)
        entry_data_emp.grid(row=3, column=1)

        ttk.Label(frame, text="Data Devolução:").grid(row=1, column=2, sticky="e")
        entry_data_dev = ttk.Entry(frame, width=20)
        entry_data_dev.grid(row=1, column=3)

        ttk.Label(frame, text="Devolvido (0/1):").grid(row=2, column=2, sticky="e")
        entry_devolvido = ttk.Entry(frame, width=20)
        entry_devolvido.grid(row=2, column=3)
        entry_devolvido.insert(0, "0")

        cols = ("ID", "Usuário", "Livro", "DataEmp", "DataDev", "Devolvido")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        tree.grid(row=5, column=0, columnspan=6, pady=15, sticky="nsew")

        frame.rowconfigure(5, weight=1)
        frame.columnconfigure(5, weight=1)

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=140)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute(
                "SELECT id, id_usuario, id_livro, data_emprestimo, data_devolucao, devolvido FROM emprestimos ORDER BY id ASC"
            )
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_id_usuario.delete(0, tk.END)
            entry_id_livro.delete(0, tk.END)
            entry_data_emp.delete(0, tk.END)
            entry_data_dev.delete(0, tk.END)
            entry_devolvido.delete(0, tk.END)
            entry_devolvido.insert(0, "0")

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, id_usuario, id_livro, data_emp, data_dev, devolvido = tree.item(item)['values']
                entry_id_usuario.delete(0, tk.END)
                entry_id_usuario.insert(0, id_usuario)
                entry_id_livro.delete(0, tk.END)
                entry_id_livro.insert(0, id_livro)
                entry_data_emp.delete(0, tk.END)
                entry_data_emp.insert(0, data_emp)
                entry_data_dev.delete(0, tk.END)
                entry_data_dev.insert(0, data_dev or "")
                entry_devolvido.delete(0, tk.END)
                entry_devolvido.insert(0, devolvido)

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            try:
                id_usuario = int(entry_id_usuario.get())
                id_livro = int(entry_id_livro.get())
                devolvido = int(entry_devolvido.get() or 0)
            except ValueError:
                messagebox.showerror("Erro", "IDs e devolvido devem ser números inteiros.")
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "INSERT INTO emprestimos (id_usuario, id_livro, data_emprestimo, data_devolucao, devolvido) VALUES (?, ?, ?, ?, ?)",
                    (id_usuario, id_livro, entry_data_emp.get(), entry_data_dev.get() or None, devolvido)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Empréstimo cadastrado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar empréstimo: {e}")
            finally:
                conn.close()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um empréstimo.")
                return
            try:
                id_usuario = int(entry_id_usuario.get())
                id_livro = int(entry_id_livro.get())
                devolvido = int(entry_devolvido.get() or 0)
            except ValueError:
                messagebox.showerror("Erro", "IDs e devolvido devem ser números inteiros.")
                return
            id_emp = tree.item(item)['values'][0]
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "UPDATE emprestimos SET id_usuario=?, id_livro=?, data_emprestimo=?, data_devolucao=?, devolvido=? WHERE id=?",
                    (id_usuario, id_livro, entry_data_emp.get(), entry_data_dev.get() or None, devolvido, id_emp)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Empréstimo atualizado com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar empréstimo: {e}")
            finally:
                conn.close()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione um empréstimo.")
                return
            id_emp = tree.item(item)['values'][0]
            if not messagebox.askyesno("Confirmar", "Deseja realmente remover o empréstimo?"):
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute("DELETE FROM emprestimos WHERE id=?", (id_emp,))
                conn.commit()
                messagebox.showinfo("Sucesso", "Empréstimo removido.")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao remover empréstimo: {e}")
            finally:
                conn.close()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=4, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=4, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=4, column=3, pady=5)

    def janela_crud_reservas(self):
        win = tk.Toplevel(self)
        win.title("CRUD Reservas")
        win.geometry("850x520")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Reservas", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=5, pady=10)

        ttk.Label(frame, text="ID Usuário:").grid(row=1, column=0, sticky="e")
        entry_id_usuario = ttk.Entry(frame, width=20)
        entry_id_usuario.grid(row=1, column=1)

        ttk.Label(frame, text="ID Livro:").grid(row=2, column=0, sticky="e")
        entry_id_livro = ttk.Entry(frame, width=20)
        entry_id_livro.grid(row=2, column=1)

        ttk.Label(frame, text="Ativa (0/1):").grid(row=3, column=0, sticky="e")
        entry_ativa = ttk.Entry(frame, width=20)
        entry_ativa.grid(row=3, column=1)
        entry_ativa.insert(0, "1")

        cols = ("ID", "Usuário", "Livro", "Ativa")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        tree.grid(row=5, column=0, columnspan=5, pady=15, sticky="nsew")

        frame.rowconfigure(5, weight=1)
        frame.columnconfigure(4, weight=1)

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=180)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute("SELECT id, id_usuario, id_livro, ativa FROM reservas ORDER BY id ASC")
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_id_usuario.delete(0, tk.END)
            entry_id_livro.delete(0, tk.END)
            entry_ativa.delete(0, tk.END)
            entry_ativa.insert(0, "1")

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, id_usuario, id_livro, ativa = tree.item(item)['values']
                entry_id_usuario.delete(0, tk.END)
                entry_id_usuario.insert(0, id_usuario)
                entry_id_livro.delete(0, tk.END)
                entry_id_livro.insert(0, id_livro)
                entry_ativa.delete(0, tk.END)
                entry_ativa.insert(0, ativa)

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            try:
                id_usuario = int(entry_id_usuario.get())
                id_livro = int(entry_id_livro.get())
                ativa = int(entry_ativa.get() or 1)
            except ValueError:
                messagebox.showerror("Erro", "IDs e Ativa devem ser números inteiros.")
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "INSERT INTO reservas (id_usuario, id_livro, ativa) VALUES (?, ?, ?)",
                    (id_usuario, id_livro, ativa)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Reserva cadastrada com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar reserva: {e}")
            finally:
                conn.close()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione uma reserva.")
                return
            try:
                id_usuario = int(entry_id_usuario.get())
                id_livro = int(entry_id_livro.get())
                ativa = int(entry_ativa.get() or 1)
            except ValueError:
                messagebox.showerror("Erro", "IDs e Ativa devem ser números inteiros.")
                return
            id_res = tree.item(item)['values'][0]
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "UPDATE reservas SET id_usuario=?, id_livro=?, ativa=? WHERE id=?",
                    (id_usuario, id_livro, ativa, id_res)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Reserva atualizada com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar reserva: {e}")
            finally:
                conn.close()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione uma reserva.")
                return
            id_res = tree.item(item)['values'][0]
            if not messagebox.askyesno("Confirmar", "Deseja realmente remover a reserva?"):
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute("DELETE FROM reservas WHERE id=?", (id_res,))
                conn.commit()
                messagebox.showinfo("Sucesso", "Reserva removida.")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao remover reserva: {e}")
            finally:
                conn.close()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=4, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=4, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=4, column=3, pady=5)

    def janela_crud_vendas(self):
        win = tk.Toplevel(self)
        win.title("CRUD Vendas")
        win.geometry("900x540")

        frame = ttk.Frame(win)
        frame.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="CRUD Vendas", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=6, pady=10)

        ttk.Label(frame, text="ID Cliente:").grid(row=1, column=0, sticky="e")
        entry_id_cliente = ttk.Entry(frame, width=20)
        entry_id_cliente.grid(row=1, column=1)

        ttk.Label(frame, text="ID Produto (Livro):").grid(row=2, column=0, sticky="e")
        entry_id_produto = ttk.Entry(frame, width=20)
        entry_id_produto.grid(row=2, column=1)

        ttk.Label(frame, text="Quantidade:").grid(row=3, column=0, sticky="e")
        entry_qtd = ttk.Entry(frame, width=20)
        entry_qtd.grid(row=3, column=1)

        ttk.Label(frame, text="Data Venda:").grid(row=1, column=2, sticky="e")
        entry_data_venda = ttk.Entry(frame, width=20)
        entry_data_venda.grid(row=1, column=3)

        cols = ("ID", "Cliente", "Produto", "Qtd", "Data")
        tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        tree.grid(row=5, column=0, columnspan=6, pady=15, sticky="nsew")

        frame.rowconfigure(5, weight=1)
        frame.columnconfigure(5, weight=1)

        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        def preencher_tree():
            for item in tree.get_children():
                tree.delete(item)
            conn = create_connection()
            cur = conn.cursor()
            cur.execute("SELECT id, id_cliente, id_produto, quantidade, data_venda FROM vendas ORDER BY id ASC")
            for row in cur.fetchall():
                tree.insert("", tk.END, values=row)
            conn.close()

        def limpar_campos():
            entry_id_cliente.delete(0, tk.END)
            entry_id_produto.delete(0, tk.END)
            entry_qtd.delete(0, tk.END)
            entry_data_venda.delete(0, tk.END)

        preencher_tree()

        def ao_selecionar(event):
            item = tree.selection()
            if item:
                _id, id_cliente, id_produto, qtd, data_venda = tree.item(item)['values']
                entry_id_cliente.delete(0, tk.END)
                entry_id_cliente.insert(0, id_cliente)
                entry_id_produto.delete(0, tk.END)
                entry_id_produto.insert(0, id_produto)
                entry_qtd.delete(0, tk.END)
                entry_qtd.insert(0, qtd)
                entry_data_venda.delete(0, tk.END)
                entry_data_venda.insert(0, data_venda)

        tree.bind("<<TreeviewSelect>>", ao_selecionar)

        def acao_cadastrar():
            try:
                id_cliente = int(entry_id_cliente.get())
                id_produto = int(entry_id_produto.get())
                qtd = int(entry_qtd.get())
            except ValueError:
                messagebox.showerror("Erro", "IDs e Quantidade devem ser números inteiros.")
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "INSERT INTO vendas (id_cliente, id_produto, quantidade, data_venda) VALUES (?, ?, ?, ?)",
                    (id_cliente, id_produto, qtd, entry_data_venda.get())
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Venda cadastrada com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao cadastrar venda: {e}")
            finally:
                conn.close()

        def acao_editar():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione uma venda.")
                return
            try:
                id_cliente = int(entry_id_cliente.get())
                id_produto = int(entry_id_produto.get())
                qtd = int(entry_qtd.get())
            except ValueError:
                messagebox.showerror("Erro", "IDs e Quantidade devem ser números inteiros.")
                return
            id_venda = tree.item(item)['values'][0]
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute(
                    "UPDATE vendas SET id_cliente=?, id_produto=?, quantidade=?, data_venda=? WHERE id=?",
                    (id_cliente, id_produto, qtd, entry_data_venda.get(), id_venda)
                )
                conn.commit()
                messagebox.showinfo("Sucesso", "Venda atualizada com sucesso!")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao atualizar venda: {e}")
            finally:
                conn.close()

        def acao_remover():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione uma venda.")
                return
            id_venda = tree.item(item)['values'][0]
            if not messagebox.askyesno("Confirmar", "Deseja realmente remover a venda?"):
                return
            conn = create_connection()
            cur = conn.cursor()
            try:
                cur.execute("DELETE FROM vendas WHERE id=?", (id_venda,))
                conn.commit()
                messagebox.showinfo("Sucesso", "Venda removida.")
                preencher_tree()
                limpar_campos()
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao remover venda: {e}")
            finally:
                conn.close()

        ttk.Button(frame, text="Cadastrar", command=acao_cadastrar).grid(row=4, column=0, pady=5)
        ttk.Button(frame, text="Editar", command=acao_editar).grid(row=4, column=1, pady=5)
        ttk.Button(frame, text="Remover", command=acao_remover).grid(row=4, column=2, pady=5)
        ttk.Button(frame, text="Limpar Campos", command=limpar_campos).grid(row=4, column=3, pady=5)


if __name__ == "__main__":
    app = BibliotecaApp()
    app.mainloop()
