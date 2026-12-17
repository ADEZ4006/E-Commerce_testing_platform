from playwright.sync_api import expect

def test_catalogo_carga(page):
    page.goto("http://127.0.0.1:5000")
    expect(page.get_by_text("Camisa Negra")).to_be_visible()
    expect(page.get_by_text("Gorra Roja")).to_be_visible()