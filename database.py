import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "catalog.db")


def get_db():
    """Opens a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.executescript("""
    CREATE TABLE products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    category VARCHAR (100) NOT NULL,
    price float NOT NULL,
    stock integer NOT NULL DEFAULT(0),
    description VARCHAR(100),
    created_at timestamp DEFAULT CURRENT_TIMESTAMP
    );
    INSERT INTO products (name, category, price, stock, description) VALUES ("peça1", "Periféricos",0.5 ,10,"bla");
    INSERT INTO products (name, category, price, stock, description) VALUES ("peça2", "Periféricos",0.5 ,10,"bla");
    INSERT INTO products (name, category, price, stock, description) VALUES ("peça3", "Periféricos",0.5 ,9,"bla");
    INSERT INTO products (name, category, price, stock, description) VALUES ("peça4", "Audio",20.1 ,20,"bla");
    INSERT INTO products (name, category, price, stock) VALUES ("peça5", "Periféricos",0.5 ,10);
    INSERT INTO products (name, category, price, stock, description) VALUES ("peça6", "Monitores",0.5 ,10,"bla");
    INSERT INTO products (name, category, price, stock, description) VALUES ("peça7", "Monitores",0.5 ,10,"bla");
    INSERT INTO products (name, category, price, stock, description) VALUES ("peça8", "Monitores",0.5 ,10,"bla");
    """)
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
