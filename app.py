from flask import Flask, render_template, abort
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
# Implementa a rota GET /  que:
#   1. Abre ligação à BD com get_db()
#   2. Obtém todos os produtos ordenados por nome
#   3. Renderiza o template "list.html" passando a lista de produtos
#
# Dica: usa conn.execute("SELECT ...").fetchall()
# ---------------------------------------------------------------------------
@app.route("/")
def product_list():
    conn=get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products ORDER BY name")
    products = cursor.fetchall()
    cursor.close()
    conn.close()
    total=len(products)
    return render_template("list.html", products=products, total=total)
    


# ---------------------------------------------------------------------------
# TAREFA 2 — Detalhe de produto
# ---------------------------------------------------------------------------
# Implementa a rota GET /product/<int:product_id> que:
#   1. Abre ligação à BD com get_db()
#   2. Obtém o produto com o id correspondente
#   3. Se não existir, devolve 404 (usa abort(404))
#   4. Renderiza o template "detail.html" passando o produto
# ---------------------------------------------------------------------------
'''@app.route("/product/<int:product_id>")
def product_detail(product_id):
    conn=get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM products WHERE id = ?",(product_id))   
        product = cursor.fetchone()
    except:
        raise abort(404)
    cursor.close()
    conn.close()
    return render_template("detail.html", product=product)'''

@app.route("/product/<int:product_id>")
def product_detail(product_id):
    conn = get_db()
    product = conn.execute(
        "SELECT * FROM products WHERE id = ?", (product_id,)
    ).fetchone()
    if product is None:
        abort(404)
    if (product["stock"] > 0):
        message= "Disponível"
    else:
        message= "Não disponível"
    conn.close()
    return render_template("detail.html", product=product, message=message)


# ---------------------------------------------------------------------------
# TAREFA EXTRA (opcional) — Filtro por categoria
# ---------------------------------------------------------------------------
# Adiciona à rota "/" suporte ao query param ?category=<nome>
# para filtrar apenas os produtos dessa categoria.
# Exemplo: GET /?category=Periféricos
# ---------------------------------------------------------------------------


if __name__ == "__main__":
    app.run(debug=True)
