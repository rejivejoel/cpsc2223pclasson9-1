"""
Campus Café — Phase 3, Part A: Main program.
This file should be SHORT — the work happens in cafe_functions.py.
"""

# TODO 1: import cafe_functions with the alias cf
import cafe_functions as cf

# TODO 2: also import display_menu directly with  from ... import ...
from cafe_functions import display_menu

menu = {
    "espresso":    {"price": 3.00, "category": "drink"},
    "latte":       {"price": 4.75, "category": "drink"},
    "drip coffee": {"price": 2.50, "category": "drink"},
    "chai tea":    {"price": 4.25, "category": "drink"},
    "bagel":       {"price": 3.25, "category": "food"},
    "croissant":   {"price": 3.75, "category": "food"},
}

# TODO 3: display the menu (use the default title)
display_menu(menu)
# TODO 4: create customer = cf.build_customer("guest", "user", student=False)
customer = cf.build_customer("guest", "user", student=False)
# TODO 5: the ordering loop — use while True and break when they type
#         'done'. Use cf.get_quantity() and cf.add_to_cart(... qty=qty)
cart = {}

cart = {}

while True:
    item = input("What would you like? (type 'done' to finish): ").lower().strip()

    if item == "done":
        break

    if item not in menu:
        print("Sorry, that item is not on the menu.")
        continue

    qty = cf.get_quantity(f"  How many {item}s? ")
    cf.add_to_cart(cart, item, qty=qty)
# TODO 6: if the cart is empty print a message; otherwise ask if they are a
#         student, call prepare_items (pass a COPY: list(cart.keys())),
#         then get_discount_rate, calculate_subtotal, calculate_totals,
#         and print_receipt.
if not cart:
    print("Your cart is empty. Thanks for visiting Campus Café!")
else:
    print()
    answer = input("Are you a student? (yes/no): ").lower().strip()
    customer["student"] = answer in ("yes", "y")

    pending = list(cart.keys())
    prepared = []
    cf.prepare_items(pending, prepared)

    item_count = sum(cart.values())
    discount_rate = cf.get_discount_rate(item_count, customer["student"])
    subtotal = cf.calculate_subtotal(cart, menu)
    totals = cf.calculate_totals(subtotal, discount_rate)
    cf.print_receipt(cart, menu, totals)
# TODO 7: *args demo — print cf.quick_order("latte", "bagel", "latte")
print("\nThe usual order would be:", cf.quick_order("latte", "bagel", "latte"))
