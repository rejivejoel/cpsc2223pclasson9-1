"""
Campus Café — Phase 3, Part B: Main program using classes.
"""

from random import choice                          # standard library

# TODO 1: import MenuItem, Drink, Customer, and Order from cafe
from cafe import MenuItem, Drink, Customer, Order

DRINKS = {"espresso": 3.00, "latte": 4.75, "drip coffee": 2.50, "chai tea": 4.25}
FOODS = {"bagel": 3.25, "croissant": 3.75}


def show_menu():
    """Print DRINKS and FOODS, then use choice() to announce a random
    food special."""
    print("===== CAMPUS CAFÉ MENU =====")
    print("Drinks (small / +$0.50 medium / +$1.00 large):")

    for name, price in DRINKS.items():
        print(f"  {name.title():<15} $ {price:.2f}")

    print("Food:")

    for name, price in FOODS.items():
        print(f"  {name.title():<15} $ {price:.2f}")

    print(f"\nToday's random special pick: {choice(list(FOODS)).title()}!")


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
        try:
            qty = int(input("  How many? "))

            if 0 <= qty <= 20:
                return qty

            print("  Please enter a number from 0 to 20.")

        except ValueError:
            print("  Please enter a whole number.")


def main():
    # TODO 5: show the menu; ask first name, last name, and student status;
    #         create a Customer and an Order.
    show_menu()

    print()

    first = input("First name: ")
    last = input("Last name: ")
    student = input("Are you a student? (yes/no): ").lower().strip()

    customer = Customer(first, last, student == "yes")
    order = Order(customer)

    # TODO 6: ordering loop. If the name is in DRINKS make a Drink (ask the
    #         size); elif in FOODS make a MenuItem; else print sorry and
    #         continue. Then order.add_item(item, ask_quantity()).
    while True:
        name = input("\nWhat would you like? (type 'done' to finish): ").lower().strip()

        if name == "done":
            break

        if name in DRINKS:
            item = Drink(name, DRINKS[name], ask_size())

        elif name in FOODS:
            item = MenuItem(name, FOODS[name])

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

    print(f"\n{customer.full_name()} now has {customer.loyalty_points} loyalty points.")


main()