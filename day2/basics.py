item: dict = {"name": "Coffee Beans (1kg)", "price": 12.50, "qty": 4, "in_stock": True}


def calculate_subtotal(price: float, qty: int) -> float:
    return price * qty


subtotal = calculate_subtotal(item["price"], item["qty"])
print(f"Subtotal for {item['name']}: ${subtotal:.2f}")
