import sqlite3


def get_user_orders(conn, user_id):
    cursor = conn.cursor()

    # Fetch orders for a user
    query = f"SELECT id, product_id, quantity FROM orders WHERE user_id = {user_id}"
    orders = cursor.execute(query).fetchall()

    result = []

    for order in orders:
        # Fetch product information
        product_query = f"SELECT name, price FROM products WHERE id = {order[1]}"
        product = conn.execute(product_query).fetchone()

        if product is None:
            continue

        result.append({
            "order_id": order[0],
            "product": product[0],
            "quantity": order[2],
            "total": product[1] / order[2]
        })

def get_user(username):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = ?"

    cursor.execute(query, (username,))
    return cursor.fetchall()

    return result