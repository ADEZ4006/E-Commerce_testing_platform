# E-Commerce testing platform
![Python
tests](https://github.com/ADEZ4006/E-Commerce-testing-platform/actions/workflows/python-tests.yml/badge.svg)
Flask store with end to end tests in Python (Playwright + Pytest).

## Tests
- Catalog smoke test
- Cart total ($65)
- Checkout saves the order (verified in SQLite with SQL)
- Known bug: checkout accepts invalid email (marked xfail)
- API: POST /api/pedidos returns 201

## Run
pip install flask pytest pytest-playwright
playwright install chromium
python tienda/crear_db.py
python tienda/app.py

In another terminal with the tienda running:
python -m pytest test_python -v