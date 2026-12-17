import pytest
import sqlite3
from playwright.sync_api import expect

@pytest.mark.xfail(reason="Know bug: checkout accepts invalid email", strict=True)

def test_checkout_email(page):
    page.goto("http://127.0.0.1:5000/agregar/2")
    page.goto("http://127.0.0.1:5000/checkout")
    page.get_by_placeholder("tu correo").fill("abc")
    page.get_by_role("button", name="Confirmar compra").click()
    conexion = sqlite3.connect("tienda.db")
    fila = conexion.execute("SELECT email FROM ordenes ORDER BY id DESC LIMIT 2").fetchone()
    assert fila[0] != "abc"