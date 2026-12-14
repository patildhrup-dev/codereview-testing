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

def calculate_discount(price, discount):
    return price - (price * discount / 100)
def test_pr_review(repo_owner: str, repo_name: str, pr_number: int):
    # 1. Trigger a new review session (Ingest -> Analyze -> Agents -> Conflicts -> Synthesis)
    res = requests.post(
        f"{BASE_URL}/reviews",
        json={"repo_owner": repo_owner, "repo_name": repo_name, "pr_number": pr_number},
        timeout=15,
    )
    res.raise_for_status()
    review_id = res.json()["id"]
    print(f"Started review session: {review_id}")

    # 2. Poll until the pipeline pauses at AWAITING_APPROVAL
    while True:
        status_res = requests.get(f"{BASE_URL}/reviews/{review_id}", timeout=10)
        status_res.raise_for_status()
        data = status_res.json()
        status = data.get("status")
        print(f"Current status: {status}")

        if status in ("AWAITING_APPROVAL", "FAILED", "PUBLISHED"):
            return data
        time.sleep(3)

    return result