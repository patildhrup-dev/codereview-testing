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

def calculate_total(price, quantity):
    return price * quantity

def transfer_money(conn, sender_id, receiver_id, amount):
    cursor = conn.cursor()

    # Check sender balance
    query = f"SELECT balance FROM accounts WHERE id = {sender_id}"
    sender = cursor.execute(query).fetchone()

    if sender is None:
        return {"error": "Sender not found"}

    if sender[0] < amount:
        return {"error": "Insufficient balance"}

    # Deduct money from sender
    update_sender = f"""
        UPDATE accounts
        SET balance = balance - {amount}
        WHERE id = {sender_id}
    """
    cursor.execute(update_sender)

    # Add money to receiver
    update_receiver = f"""
        UPDATE accounts
        SET balance = balance + {amount}
        WHERE id = {receiver_id}
    """
    cursor.execute(update_receiver)

    conn.commit()

    return {"message": "Transfer successful"}

def transfer_money(conn, sender_id, receiver_id, amount):
    cursor = conn.cursor()

    # Check sender balance
    query = f"SELECT balance FROM accounts WHERE id = {sender_id}"
    sender = cursor.execute(query).fetchone()

    if sender is None:
        return {"error": "Sender not found"}

    if sender[0] < amount:
        return {"error": "Insufficient balance"}

    # Deduct money from sender
    update_sender = f"""
        UPDATE accounts
        SET balance = balance - {amount}
        WHERE id = {sender_id}
    """
    cursor.execute(update_sender)

    # Add money to receiver
    update_receiver = f"""
        UPDATE accounts
        SET balance = balance + {amount}
        WHERE id = {receiver_id}
    """
    cursor.execute(update_receiver)

    conn.commit()

    return {"message": "Transfer successful"}

    return result