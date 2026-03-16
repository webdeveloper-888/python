import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "catalog.db")


def get_db():
    """Opens a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    TAREFA 0 — Cria as tabelas e insere dados de exemplo.

    Requisitos da tabela 'products':
        - id          → chave primária, inteiro auto-incrementado
        - name        → texto, obrigatório
        - category    → texto, obrigatório  (ex: 'Periféricos', 'Monitores', 'Áudio', …)
        - price       → número decimal, obrigatório
        - stock       → inteiro, obrigatório, default 0
        - description → texto, opcional
        - created_at  → data de criação, preenchida automaticamente pela BD

    Insere pelo menos 8 produtos de exemplo em categorias variadas.
    """
    # TODO: implementa a criação da tabela e a inserção dos dados de exemplo
    pass


if __name__ == "__main__":
    init_db()
