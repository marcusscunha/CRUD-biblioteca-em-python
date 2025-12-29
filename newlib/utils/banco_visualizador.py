import tkinter as tk
from tkinter import ttk, messagebox
from database import create_connection


def visualizar_tabela(nome_tabela: str):
    """Abre uma janela Tkinter mostrando o conteúdo da tabela informada."""
    if not nome_tabela:
        messagebox.showerror("Erro", "Informe o nome de uma tabela.")
        return

    conn = create_connection()
    cur = conn.cursor()

    try:
        cur.execute(f"PRAGMA table_info({nome_tabela})")
        colunas_info = cur.fetchall()

        if not colunas_info:
            messagebox.showerror("Erro", f"A tabela '{nome_tabela}' não existe.")
            return

        colunas = [c[1] for c in colunas_info]

        cur.execute(f"SELECT * FROM {nome_tabela}")
        dados = cur.fetchall()

    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao visualizar tabela:\n{e}")
        return
    finally:
        conn.close()

    janela = tk.Toplevel()
    janela.title(f"Tabela: {nome_tabela}")
    janela.geometry("900x500")

    frame = ttk.Frame(janela)
    frame.pack(fill=tk.BOTH, expand=True)

    tabela = ttk.Treeview(frame, columns=colunas, show="headings")
    tabela.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    for col in colunas:
        tabela.heading(col, text=col)
        tabela.column(col, width=150)

    for linha in dados:
        tabela.insert("", tk.END, values=linha)

    scrollbar_y = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tabela.yview)
    tabela.configure(yscrollcommand=scrollbar_y.set)
    scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

    scrollbar_x = ttk.Scrollbar(janela, orient=tk.HORIZONTAL, command=tabela.xview)
    tabela.configure(xscrollcommand=scrollbar_x.set)
    scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)
