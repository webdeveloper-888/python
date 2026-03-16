import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "catalog.db")


def get_db():
    """Opens a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Creates tables and seeds sample data."""
    conn = get_db()
    cur = conn.cursor()

    cur.executescript("""
        DROP TABLE IF EXISTS products;

        CREATE TABLE products (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            category    TEXT    NOT NULL,
            price       REAL    NOT NULL,
            stock       INTEGER NOT NULL DEFAULT 0,
            description TEXT,
            created_at  TEXT    NOT NULL DEFAULT (date('now'))
        );

        INSERT INTO products (name, category, price, stock, description) VALUES
            ('Teclado Mecânico TKL',   'Periféricos', 89.99,  14, 'Teclado tenkeyless com switches blue, retroiluminação RGB e estrutura em alumínio.'),
            ('Rato Sem Fio ErgoGrip',  'Periféricos', 45.00,   8, 'Rato ergonómico com autonomia de 60 dias, sensor óptico de 1600 DPI e 6 botões programáveis.'),
            ('Monitor 27" IPS 144Hz',  'Monitores',  329.90,   5, 'Painel IPS Full HD, tempo de resposta 1ms, compatível com FreeSync e HDMI/DisplayPort.'),
            ('Cadeira Gaming ProSeat', 'Mobiliário',  219.00,   3, 'Cadeira com apoio lombar ajustável, revestimento em PU, altura e inclinação reguláveis.'),
            ('Headset USB Surround 7.1','Áudio',      59.99,  20, 'Auscultadores com som surround virtual, microfone com cancelamento de ruído e controlos no cabo.'),
            ('Webcam Full HD 1080p',   'Periféricos', 79.50,  11, 'Câmara com autofoco, microfone integrado, campo de visão de 90° e suporte universal.'),
            ('Hub USB-C 7 em 1',       'Acessórios',  34.99,  25, 'Expansor com HDMI 4K, 3×USB-A, USB-C PD 100W, leitor SD/microSD.'),
            ('SSD Externo 1TB',        'Armazenamento',109.00, 7, 'Unidade portátil USB 3.2 Gen 2 com velocidades de leitura até 1050 MB/s e caixa resistente a choques.'),
            ('Tapete de Rato XL',      'Periféricos', 19.99,  30, 'Tapete 80×40 cm com superfície otimizada para toda a gama de DPIs e base antiderrapante.'),
            ('Colunas 2.1 Stereo',     'Áudio',       74.90,   6, 'Sistema de som com subwoofer de 15W, 2 satélites de 5W cada, entrada aux e controlo de volume.');
    """)

    conn.commit()
    conn.close()
    print(f"Base de dados inicializada em: {DB_PATH}")


if __name__ == "__main__":
    init_db()
