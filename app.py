from flask import Flask, render_template, abort, request
from database import get_db, init_db
import os

app = Flask(__name__)


# ---------------------------------------------------------------------------
# Inicialização automática da base de dados na primeira execução
# ---------------------------------------------------------------------------
if not os.path.exists(os.path.join(os.path.dirname(__file__), "catalog.db")):
    init_db()


# ---------------------------------------------------------------------------
# TAREFA 1 — Listagem de produtos
# ---------------------------------------------------------------------------
@app.route("/")
def product_list():
    conn = get_db()

    category = request.args.get("category")

    if category:
        products = conn.execute(
            "SELECT * FROM products WHERE category = ? ORDER BY name",
            (category,)
        ).fetchall()
    else:
        products = conn.execute(
            "SELECT * FROM products ORDER BY name"
        ).fetchall()

    conn.close()

    return render_template("list.html", products=products)


# ---------------------------------------------------------------------------
# TAREFA 2 — Detalhe de produto
# ---------------------------------------------------------------------------
@app.route("/product/<int:product_id>")
def product_detail(product_id):
    conn = get_db()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    conn.close()

    if product is None:
        abort(404)

    return render_template("detail.html", product=product)


if __name__ == "__main__":
    app.run(debug=True)
