from flask import Flask, jsonify, session, redirect, request
import sqlite3
import os

def obtener_products():
    conn = sqlite3.connect("tienda.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    productos = cursor.fetchall()
    conn.close()
    return productos

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only")

@app.route("/")
def inicio():
    productos = obtener_products()
    html = "<h1>Catalogo</h1>"
    for p in productos:
        html = html + f"<p>{p[1]} - ${p[2]} (stock: {p[3]})</p>"
    return html

@app.route("/producto/<int:id>")
def producto(id):
    conn = sqlite3.connect("tienda.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id = ?", (id,))
    p = cursor.fetchone()
    conn.close()
    if p is None:
        return "Producto no encontrado", 404
    return f"<h1>{p[1]}</h1><p>Precio: ${p[2]}</p><p>Stock: {p[3]}</p>"

@app.route("/api/productos")
def api_productos():
    productos = obtener_products()
    lista = []
    for p in productos:
        lista = lista + [{"id": p[0], "name": p[1], "price": p[2], "stock": p[3]}]
    return jsonify(lista)

@app.route("/agregar/<int:id>")
def agregar(id):
    carrito = session.get("carrito", [])
    carrito.append(id)
    session["carrito"] = carrito
    return redirect("/")

@app.route("/carrito")
def carrito():
    ids = session.get("carrito", [])
    productos = obtener_products()
    items = []
    total = 0
    for pid in ids:
        for p in productos:
            if p[0] == pid:
                items.append(p)
                total = total + p[2]
    html = "<h1>Carrito</h1>"
    for p in items:
        html = html + f"<p>{p[1]} - ${p[2]}</p>"
    html = html + f"<h2>Total: ${total}</h2>"
    return html

@app.route("/checkout")
def checkout():
    return """
    <h1>Checkout</h1>
    <form method="POST" action="/confirmar">
      <input name="email" placeholder="tu correo">
      <button type="submit">Confirmar compra</button>
    </form>
    """

@app.route("/confirmar", methods=["POST"])
def confirmar():
    email = request.form.get("email")
    ids = session.get("carrito", [])
    conexion = sqlite3.connect("tienda.db")
    cursor = conexion.cursor()
    for pid in ids:
        cantidad = ids.count(pid)
        cursor.execute(
            "INSERT INTO ordenes (producto_id, email, cantidad) VALUES (?, ?, ?)",
            (pid, email, cantidad),
        )
    conexion.commit()
    conexion.close()
    session["carrito"] = []
    return "Compra confirmada"

@app.route("/api/pedidos", methods=["POST"])
def crear_pedido():
    datos = request.get_json()
    email = datos.get("email")
    items = datos.get("items", [])
    conexion = sqlite3.connect("tienda.db")
    cursor = conexion.cursor()
    for item in items:
        cursor.execute(
            "INSERT INTO ordenes (producto_id, email, cantidad) VALUES (?, ?, ?)",
            (item["producto_id"], email, item["cantidad"]),
        )
    conexion.commit()
    conexion.close()
    return jsonify({"mensaje": "Pedido creado"}), 201

if __name__ == "__main__":
    app.run(debug=True)