def test_api_pedidos(page):
    respuesta = page.request.post("http://127.0.0.1:5000/api/pedidos", data={"email": "api@test.com", "items": [{"producto_id": 1, "cantidad": 1}]},)
    assert respuesta.status == 201