import sqlite3

conn = sqlite3.connect("tienda.db")
cursor = conn.cursor()

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL,
    stock INTEGER
    )
    """
)

products = [
    (1, "Camisa Negra", 25, 5),
    (2, "Pantalon Azul", 40, 0),
    (3, "Gorra Roja", 15, 3),
    (4, "Mochila Morada", 32, 8),
    (5, "Calcetines Blancos", 8, 4),
    (6, "Sudadera Gris", 29, 7),
    (7, "zapatos Cafes", 46, 10),
    (8, "Camisa Amarilla", 20, 20)
]

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS ordenes(
    id INTEGER PRIMARY KEY,
    producto_id INTEGER,
    email TEXT,
    cantidad INTEGER
    )
    """
)

cursor.execute("DELETE FROM products")

cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products)
conn.commit()
conn.close()
print("Base de datos creada")