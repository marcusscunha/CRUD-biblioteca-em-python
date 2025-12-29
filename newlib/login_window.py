import tkinter as tk
from tkinter import ttk, messagebox

from database import create_tables
from utils.autenticacao import login
from app import BibliotecaApp

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Login - Sistema de Biblioteca")
        self.root.geometry("350x250")
        self.root.resizable(False, False)

        create_tables()

        frame = ttk.Frame(root, padding=20)
        frame.pack(expand=True)

        ttk.Label(frame, text="Login", font=("Arial", 16, "bold")).pack(pady=10)

        ttk.Label(frame, text="Email:").pack()
        self.entry_email = ttk.Entry(frame, width=30)
        self.entry_email.pack()

        ttk.Label(frame, text="Senha:").pack(pady=5)
        self.entry_senha = ttk.Entry(frame, width=30, show="*")
        self.entry_senha.pack()

        ttk.Button(frame, text="Entrar", command=self.fazer_login).pack(pady=15)

    def fazer_login(self):
        email = self.entry_email.get().strip()
        senha = self.entry_senha.get().strip()
        user_id = login(email, senha)
        if user_id:
            messagebox.showinfo("Sucesso", "Login realizado!")
            self.root.destroy()
            app = BibliotecaApp()
            app.mainloop()
        else:
            messagebox.showerror("Erro", "Email ou senha inválidos!")

if __name__ == "__main__":
    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()
