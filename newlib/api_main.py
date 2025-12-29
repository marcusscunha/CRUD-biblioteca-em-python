from fastapi import FastAPI
from database import create_tables
from routers import (
    usuarios, clientes, funcionarios, fornecedores,
    livros, emprestimos, reservas, vendas, relatorios
)

app = FastAPI(title="API Biblioteca Completa")

create_tables()

app.include_router(usuarios.router)
app.include_router(clientes.router)
app.include_router(funcionarios.router)
app.include_router(fornecedores.router)
app.include_router(livros.router)
app.include_router(emprestimos.router)
app.include_router(reservas.router)
app.include_router(vendas.router)
app.include_router(relatorios.router)

@app.get("/")
def root():
    return {"message": "API Biblioteca funcionando!"}
