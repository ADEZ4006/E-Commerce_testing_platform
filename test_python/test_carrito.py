from playwright.sync_api import expect

def test_carrito_suma_65(page):
    page.goto("http://127.0.0.1:5000/agregar/1")
    page.goto("http://127.0.0.1:5000/agregar/1")
    page.goto("http://127.0.0.1:5000/agregar/3")
    page.goto("http://127.0.0.1:5000/carrito")
    expect(page.get_by_text("65")).to_be_visible()
