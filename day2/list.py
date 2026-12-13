items = [
    {"name": "Filter Coffee Powder", "price": 8.50, "qty": 5, "in_stock": True},
    {"name": "Milk (1L)", "price": 1.20, "qty": 20, "in_stock": True},
    {"name": "Paper Cups (100pc)", "price": 4.00, "qty": 0, "in_stock": False},
    {"name": "Sugar (5kg)", "price": 6.00, "qty": 2, "in_stock": True},
]

available_stock = [item["name"] for item in items if item["in_stock"]]

total_value = sum(item["price"] * item["qty"] for item in items if item["in_stock"])

print("Available stock items:", available_stock)
print(f"Total value of available stock: ${total_value:.2f}")
