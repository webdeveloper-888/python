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
    Cria a tabela products e insere dados de exemplo.
    """
    conn = get_db()
    cursor = conn.cursor()

    # Criar tabela
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL,
        stock INTEGER NOT NULL DEFAULT 0,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Produtos de exemplo
    products = [
        ("Rato Gaming RGB", "Periféricos", 29.99, 50, "Rato gaming com iluminação RGB"),
        ("Teclado Mecânico", "Periféricos", 79.99, 30, "Teclado mecânico com switches azuis"),
        ("Monitor 24'' Full HD", "Monitores", 149.99, 20, "Monitor IPS 24 polegadas"),
        ("Monitor 27'' QHD", "Monitores", 299.99, 15, "Monitor 27 polegadas resolução QHD"),
        ("Headphones Bluetooth", "Áudio", 59.99, 40, "Headphones sem fios com cancelamento de ruído"),
        ("Colunas PC 2.0", "Áudio", 34.99, 35, "Colunas estéreo para computador"),
        ("Webcam HD 1080p", "Acessórios", 49.99, 25, "Webcam Full HD para videoconferência"),
        ("Tapete de Rato XL", "Periféricos", 19.99, 60, "Tapete grande para rato gaming")
    ]

    # Inserir produtos
    cursor.executemany("""
        INSERT INTO products (name, category, price, stock, description)
        VALUES (?, ?, ?, ?, ?)
    """, products)

    conn.commit()
    conn.close()

    print("Base de dados inicializada com sucesso!")


if __name__ == "__main__":
    init_db()
