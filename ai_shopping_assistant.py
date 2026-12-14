#!/usr/bin/env python3
"""AI Shopping Assistant - catalogue, budget recommendations, product
comparison and a cart with discounts. Prices in INR, stdlib only."""

CATALOGUE = [
    {"id": 1, "name": "Wireless Earbuds", "category": "audio", "price": 1499, "rating": 4.3},
    {"id": 2, "name": "Bluetooth Speaker", "category": "audio", "price": 2499, "rating": 4.5},
    {"id": 3, "name": "Noise-Cancel Headphones", "category": "audio", "price": 4999, "rating": 4.7},
    {"id": 4, "name": "Smart Watch", "category": "wearable", "price": 2999, "rating": 4.2},
    {"id": 5, "name": "Fitness Band", "category": "wearable", "price": 1299, "rating": 4.0},
    {"id": 6, "name": "Mechanical Keyboard", "category": "computer", "price": 3499, "rating": 4.6},
    {"id": 7, "name": "Wireless Mouse", "category": "computer", "price": 899, "rating": 4.4},
    {"id": 8, "name": "Laptop Stand", "category": "computer", "price": 1199, "rating": 4.1},
    {"id": 9, "name": "LED Desk Lamp", "category": "home", "price": 999, "rating": 4.3},
    {"id": 10, "name": "Electric Kettle", "category": "home", "price": 1399, "rating": 4.2},
]
COUPONS = {"SAVE10": 10, "STUDENT15": 15, "FIRST5": 5}  # percent off


def find(product_id):
    for p in CATALOGUE:
        if p["id"] == product_id:
            return p
    return None


def recommend(budget, category=None, limit=3):
    """Best value = rating per 1000 rupees, within budget."""
    pool = [p for p in CATALOGUE if p["price"] <= budget
            and (category is None or p["category"] == category)]
    pool.sort(key=lambda p: -(p["rating"] / p["price"]))
    return pool[:limit]


def compare(id_a, id_b):
    a, b = find(id_a), find(id_b)
    if not a or not b:
        return "One of those product IDs does not exist."
    cheaper = a if a["price"] < b["price"] else b
    better_rated = a if a["rating"] > b["rating"] else b
    return (f"{a['name']}: Rs {a['price']}, rating {a['rating']}\n"
            f"{b['name']}: Rs {b['price']}, rating {b['rating']}\n"
            f"Cheaper: {cheaper['name']} | Better rated: {better_rated['name']}")


class Cart:
    def __init__(self):
        self.items = {}  # id -> qty

    def add(self, product_id, qty=1):
        if find(product_id) is None:
            return f"Product {product_id} not found."
        if qty <= 0:
            return "Quantity must be positive."
        self.items[product_id] = self.items.get(product_id, 0) + qty
        return f"Added {qty} x {find(product_id)['name']}"

    def subtotal(self):
        return sum(find(i)["price"] * q for i, q in self.items.items())

    def total(self, coupon=None):
        sub = self.subtotal()
        discount = sub * COUPONS.get((coupon or "").upper(), 0) / 100
        delivery = 0 if sub - discount >= 999 or sub == 0 else 49
        return {"subtotal": sub, "discount": round(discount, 2),
                "delivery": delivery,
                "total": round(sub - discount + delivery, 2)}

    def receipt(self, coupon=None):
        lines = ["--- Cart ---"]
        for i, q in self.items.items():
            p = find(i)
            lines.append(f"{p['name']} x{q}  Rs {p['price'] * q}")
        t = self.total(coupon)
        lines += [f"Subtotal : Rs {t['subtotal']}",
                  f"Discount : -Rs {t['discount']} ({coupon or 'no coupon'})",
                  f"Delivery : Rs {t['delivery']}",
                  f"TOTAL    : Rs {t['total']}"]
        return "\n".join(lines)


if __name__ == "__main__":
    print("=" * 56); print("AI SHOPPING ASSISTANT - demo"); print("=" * 56)
    print("\nBest value under Rs 2000:")
    for p in recommend(2000):
        print(f"  {p['name']} - Rs {p['price']} (rating {p['rating']})")
    print("\nBest audio under Rs 3000:")
    for p in recommend(3000, category="audio"):
        print(f"  {p['name']} - Rs {p['price']} (rating {p['rating']})")
    print("\nCompare earbuds vs headphones:")
    print(compare(1, 3))
    cart = Cart()
    print("\n" + cart.add(1))
    print(cart.add(7, 2))
    print(cart.add(99))  # graceful error
    print("\n" + cart.receipt("STUDENT15"))
