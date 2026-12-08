"""
Campus Café — Phase 3, Part A: Refactor into functions
Python Crash Course, Chapter 8

Your name: Joel Rejive

Move the logic from your Phase 2 program into these functions.
Replace each 'pass' with working code. Then finish order_app_functions.py.
"""

TAX_RATE = 0.0925
BULK_THRESHOLD = 5
BULK_DISCOUNT = 0.10
STUDENT_DISCOUNT = 0.15


def display_menu(menu, title="Campus Café"):
    """Print the menu grouped by category. 'title' has a DEFAULT value."""
    print(title)
    for category in ("drink", "food"):
        print(f"\n{category.title()}s:")
        for item, details in menu.items():
            if details["category"] == category:
                print(f"{item.title():<22} ${details['price']:>5.2f}")


def add_to_cart(cart, item, qty=1):
    """Add qty of item to the cart dictionary. Modifies cart IN PLACE
    (return nothing)."""
    if qty > 0:
        cart[item] = cart.get(item, 0) + qty


def get_quantity(prompt):
    """Keep asking with input(prompt) until the user types a whole number
    from 0 to 20. RETURN that number as an int."""
    while True:
        try:
            quantity = int(input(prompt))
            if 0 <= quantity <= 20:
                return quantity
            print("Please enter a whole number from 0 to 20.")
        except ValueError:
            print("Please enter a valid whole number.")


def calculate_subtotal(cart, menu):
    """RETURN the pre-discount subtotal for the cart."""
    subtotal = 0
    for item, quantity in cart.items():
        subtotal += menu[item]["price"] * quantity
    return round(subtotal, 2)


def get_discount_rate(item_count, is_student=False):
    """RETURN STUDENT_DISCOUNT for students, BULK_DISCOUNT for 5+ items,
    otherwise 0.0."""
    if is_student:
        return STUDENT_DISCOUNT
    if item_count >= BULK_THRESHOLD:
        return BULK_DISCOUNT
    return 0.0


def calculate_totals(subtotal, discount_rate, tax_rate=TAX_RATE):
    """RETURN a DICTIONARY with keys 'subtotal', 'discount', 'tax', 'total'
    (each rounded to 2 decimals). Tax applies after the discount."""
    discount = subtotal * discount_rate
    discounted_subtotal = subtotal - discount
    tax = discounted_subtotal * tax_rate
    total = discounted_subtotal + tax

    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "tax": round(tax, 2),
        "total": round(total, 2)
    }


def print_receipt(cart, menu, totals):
    """Print a formatted receipt using the totals dictionary."""
    print("\n----- RECEIPT -----")
    for item, quantity in cart.items():
        price = menu[item]["price"] * quantity
        print(f"{quantity} x {item.title():<13} $ {price:>5.2f}")
    print("-------------------------")
    print(f"{'Subtotal':<17} $ {totals['subtotal']:>5.2f}")
    print(f"{'Discount':<17} -$ {totals['discount']:>4.2f}")
    print(f"{'Tax':<17} $ {totals['tax']:>5.2f}")
    print(f"{'TOTAL':<17} $ {totals['total']:>5.2f}")


def prepare_items(pending, prepared):
    """PASSING LISTS: pop each item from pending, print
    'Barista is preparing: ...', and append it to prepared."""
    while pending:
        item = pending.pop()
        print(f"  Barista is preparing: {item.title()}")
        prepared.append(item)


def quick_order(*items):
    """*ARGS: accept any number of item names and RETURN a cart dictionary
    with 1 of each (use add_to_cart!)."""
    cart = {}
    for item in items:
        add_to_cart(cart, item)
    return cart


def build_customer(first, last, **info):
    """**KWARGS: RETURN a dictionary with first_name, last_name, and every
    extra keyword argument that was passed in."""
    customer = {"first_name": first, "last_name": last}
    customer.update(info)
    return customer
