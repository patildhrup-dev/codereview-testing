import sqlite3
from app import get_user_orders


def test_get_user_orders():
    conn = sqlite3.connect(":memory:")

    conn.execute("""
        CREATE TABLE orders (
            id INTEGER,
            user_id INTEGER,
            product_id INTEGER,
            quantity INTEGER
        )
    """)

    conn.execute("""
        CREATE TABLE products (
            id INTEGER,
            name TEXT,
            price REAL
        )
    """)

    conn.execute(
        "INSERT INTO orders VALUES (1, 101, 1, 2)"
    )

    conn.execute(
        "INSERT INTO products VALUES (1, 'Laptop', 1000)"
    )

    result = get_user_orders(conn, 101)

    assert result[0]["total"] == 2000