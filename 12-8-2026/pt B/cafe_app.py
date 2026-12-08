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
    print("\\nCampus Café Menu")
    print("------------------------------")
    print("Drinks:")
    for name, price in DRINKS.items():
        print(f"{name.title():<22} ${price:>5.2f}")
    print("\\nFoods:")
    for name, price in FOODS.items():
        print(f"{name.title():<22} ${price:>5.2f}")
    special = choice(list(FOODS.keys()))
    print(f"\\nToday's food special is {special.title()}!")


def ask_size():
    """Keep asking until the answer is a key in Drink.SIZE_UPCHARGE."""
    while True:
        size = input("Choose a size (small, medium, large): ").lower().strip()
        if size in Drink.SIZE_UPCHARGE:
            return size
        print("Please choose small, medium, or large.")


def ask_quantity():
    """Keep asking until they type a whole number 0–20; return it."""
    while True:
        try:
            quantity = int(input("How many would you like? "))
            if 0 <= quantity <= 20:
                return quantity
            print("Please enter a whole number from 0 to 20.")
        except ValueError:
            print("Please enter a valid whole number.")


def main():
    # TODO 5: show the menu; ask first name, last name, and student status;
    #         create a Customer and an Order.
    show_menu()
    first = input("First name: ").strip()
    last = input("Last name: ").strip()
    student_answer = input("Are you a student? (yes/no): ").lower().strip()
    customer = Customer(first, last, student_answer in ("yes", "y"))
    order = Order(customer)
    # TODO 6: ordering loop. If the name is in DRINKS make a Drink (ask the
    #         size); elif in FOODS make a MenuItem; else print sorry and
    #         continue. Then order.add_item(item, ask_quantity()).
    while True:
        name = input("\\nWhat would you like to order? (type 'done' to finish): ").lower().strip()
        if name == "done":
            break
        if name in DRINKS:
            item = Drink(name, DRINKS[name], ask_size())
        elif name in FOODS:
            item = MenuItem(name, FOODS[name], category="food")
        else:
            print("Sorry, that item is not on the menu.")
            continue
    # TODO 7: if the order is empty, print a message and return.
    #         Otherwise print order.receipt(), add loyalty points for the
    #         total, and print the customer's new point balance.
    if order.item_count() == 0:
        print("Your order is empty. Thanks for visiting Campus Café!")
        return

    print()
    print(order.receipt())
    customer.add_points(order.total())
    print(f"\\n{customer.full_name()}, your new loyalty point balance is {customer.loyalty_points}.")


main()
