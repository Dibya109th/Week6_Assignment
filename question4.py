# Question 4 – Shopping Discount

TAX_RATE = 0.13  # Global constant (13% VAT)


def apply_discount(price, percent):
    return price - (price * percent / 100)


def apply_tax(price):
    return price + (price * TAX_RATE)


def final_price(price, discount_pct):
    discounted_price = apply_discount(price, discount_pct)
    return apply_tax(discounted_price)


products = [
    ("Laptop", 85000, 10),
    ("Headphones", 4500, 15),
    ("Phone Case", 800, 5),
    ("USB Cable", 600, 0),
]

print("Shopping Discount Summary")
print("TAX RATE:", TAX_RATE)
print("-" * 40)

for name, price, discount in products:
    final = final_price(price, discount)

    print(f"\nProduct: {name}")
    print(f"Original Price: NPR {price:.2f}")
    print(f"Final Price: NPR {final:.2f}")