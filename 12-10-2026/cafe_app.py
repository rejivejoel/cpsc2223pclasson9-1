"""
Campus Café — Phase 3, Part B: Main program using classes.
"""

from random import choice                          # standard library
from pathlib import Path
import storage

# TODO 1: import MenuItem, Drink, Customer, and Order from cafe
from cafe import MenuItem, Drink, Customer, Order

HERE = Path(__file__).parent
MENU_FILE = HERE / "menu.json"
HISTORY_FILE = HERE / "order_history.json"
LOYALTY_FILE = HERE / "loyalty.json"


def show_menu(menu):
    """Print the menu, then use choice() to announce a random food special."""
    drinks = menu["drinks"]
    foods = menu["food"]
    print("===== CAMPUS CAFÉ MENU =====")
    print("Drinks (small / +$0.50 medium / +$1.00 large):")
    for name, price in drinks.items():
        print(f"  {name.title():<18} $ {price:.2f}")
    print("Food:")
    for name, price in foods.items():
        print(f"  {name.title():<18} $ {price:.2f}")
    if foods:
        print(f"\nToday's random special pick: {choice(list(foods)).title()}!")


def ask_size():
    """Keep asking until the answer is a key in Drink.SIZE_UPCHARGE."""
    while True:
        size = input("  Size (small/medium/large): ").lower().strip()
        if size in Drink.SIZE_UPCHARGE:
            return size
        print("  Please choose small, medium, or large.")


def ask_quantity():
    """Keep asking until they type a whole number 0–20; return it."""
    while True:
        text = input("  How many? ")
        try:
            qty = int(text)
        except ValueError:
            print("  That's not a number. Try again.")
        else:
            if 0 <= qty <= 20:
                return qty
            print("  Please enter a number from 0 to 20.")


def main():
    menu = storage.load_menu(MENU_FILE)
    drinks = menu["drinks"]
    foods = menu["food"]
    loyalty = storage.load_loyalty(LOYALTY_FILE)

    # TODO 5: show the menu; ask first name, last name, and student status;
    #         create a Customer and an Order.
    show_menu(menu)
    print()
    first = input("First name: ")
    last = input("Last name: ")
    student = input("Are you a student? (yes/no): ").lower().strip()
    customer = Customer(first, last, student == "yes")
    customer.loyalty_points = loyalty.get(customer.full_name(), 0)
    if customer.loyalty_points > 0:
        print(f"Welcome back, {customer.full_name()}! You have {customer.loyalty_points} points.")
    order = Order(customer)

    # TODO 6: ordering loop. If the name is in DRINKS make a Drink (ask the
    #         size); elif in FOODS make a MenuItem; else print sorry and
    #         continue. Then order.add_item(item, ask_quantity()).
    while True:
        name = input("\nWhat would you like? (type 'done' to finish): ").lower().strip()
        if name == "done":
            break
        if name in drinks:
            item = Drink(name, drinks[name], ask_size())
        elif name in foods:
            item = MenuItem(name, foods[name])
        else:
            print("Sorry, we don't have that item.")
            continue
        order.add_item(item, ask_quantity())

    # TODO 7: if the order is empty, print a message and return.
    #         Otherwise print order.receipt(), add loyalty points for the
    #         total, and print the customer's new point balance.
    if order.item_count() == 0:
        print("Your order is empty. Thanks for visiting Campus Café!")
        return
    print()
    print(order.receipt())
    customer.add_points(order.total())
    loyalty[customer.full_name()] = customer.loyalty_points
    storage.save_loyalty(LOYALTY_FILE, loyalty)
    print(f"\n{customer.full_name()} now has {customer.loyalty_points} loyalty points.")
    count = storage.save_order(HISTORY_FILE, order)
    print(f"Order saved. That's order #{count} in the history file.")


main()
