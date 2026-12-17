import sqlite3
from playwright.sync_api import expect

def test_checkout_guarda_orden(page):
    page.goto("http://127.0.0.1:5000/agregar/1")
    page.goto("http://127.0.0.1:5000/checkout")
    page.get_by_placeholder("tu correo").fill("test@test.com")
    page.get_by_role("button", name="Confirmar compra").click()
    conexion = sqlite3.connect("tienda.db")
    fila = conexion.execute("SELECT email FROM ordenes ORDER BY id DESC LIMIT 1").fetchone()
    assert fila[0] == "test@test.com"