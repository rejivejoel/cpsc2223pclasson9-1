
"""
Campus Café — Phase 2: Interactive Ordering
Python Crash Course, Chapters 5–7 (builds on Phase 1)

Name: Joel Rejive
Date: 12/03/2026

Our parallel lists from Phase 1 were fragile. Now the menu becomes a
dictionary, and the customer types their own order.
"""

TAX_RATE = 0.0925
CAFE_NAME = "Campus Café"
BULK_THRESHOLD = 5          # 5 or more items -> 10% off
BULK_DISCOUNT = 0.10
STUDENT_DISCOUNT = 0.15

# ---------------------------------------------------------------
# PART 1 — Chapter 6: Dictionaries
# ---------------------------------------------------------------
# A NESTED dictionary: each item maps to a dictionary of details.

menu = {
    "espresso": {"price": 3.00, "category": "drink"},
    "latte": {"price": 4.75, "category": "drink"},
    "drip coffee": {"price": 2.50, "category": "drink"},
    "chai tea": {"price": 4.25, "category": "drink"},
    "bagel": {"price": 3.25, "category": "food"},
    "croissant": {"price": 3.75, "category": "food"}
    # TODO 1: add "drip coffee" (2.50), "chai tea" (4.25),
    #         "bagel" (3.25, food), and "croissant" (3.75, food)
}

# TODO 2: Loop through menu.items() and print the menu grouped by
#         category: first all the drinks, then all the food.
#         Hint: an outer loop over ("drink", "food") and an if test.

print("\n===== CAMPUS CAFÉ MENU =====")

for category in ("drink", "food"):
    if category == "drink":
        print("\nDrinks:")
    else:
        print("\nFoods:")

    for item, details in menu.items():
        if details["category"] == category:
            print(f"  {item.title():15} $ {details['price']:.2f}")

# ---------------------------------------------------------------
# PART 2 — Chapter 7: input() and while loops
# ---------------------------------------------------------------

cart = {}            # item name -> quantity
ordering = True      # a FLAG

# TODO 3: Write a while loop that runs while ordering is True:
#   a) ask "What would you like? (type 'done' to finish): "
#      and clean the answer with strip() and lower()
#   b) if they typed 'done', set the flag to False and continue
#   c) if the item is NOT IN the menu, print a sorry message and continue
#   d) ask how many; if the answer is not .isdigit(), print a message
#      and continue
#   e) convert it with int(). If it's 0, skip it. If it's over 20,
#      print "That's a catering order — please call ahead!" and continue.
#   f) add it to the cart: cart[choice] = cart.get(choice, 0) + qty
print()
while ordering:
    choice = input(
        "What would you like? (type 'done' to finish): "
    ).strip().lower()

    if choice == "done":
        ordering = False
        continue

    if choice not in menu:
        print(f"  Sorry, we don't have '{choice}'.")
        continue

    quantity = input(
        f"  How many {choice}s? "
    )

    if not quantity.isdigit():
        print("  Please enter a whole number.")
        continue

    qty = int(quantity)

    if qty == 0:
        continue

    if qty > 20:
        print("  That's a catering order — please call ahead!")
        continue

    cart[choice] = cart.get(choice, 0) + qty

    print(f"  Added {qty} x {choice.title()}.")


# ---------------------------------------------------------------
# PART 3 — Chapter 5: if statements
# ---------------------------------------------------------------

# TODO 4: If the cart is empty, print "Your cart is empty. Come back soon!"
#         Otherwise do TODOs 5–9.

if not cart:
    print("\nYour cart is empty. Come back soon!")

# TODO 5: Ask "Are you a student? (yes/no)". is_student should be True
#         if the answer is in ("yes", "y").

else:
    # TODO 5: Student discount
    student_answer = input(
        "\nAre you a student? (yes/no): "
    ).strip().lower()

    is_student = student_answer in ("yes", "y")

    # TODO 6: Make a list called pending from the cart's keys and an empty
    #         list called prepared. Use a while loop to pop() each item from
    #         pending, print "Barista is preparing: ...", and append it to
    #         prepared.

    pending = list(cart.keys())
    prepared = []

    while pending:
        item = pending.pop()
        print(f"  Barista is preparing: {item.title()}")
        prepared.append(item)


# TODO 7: Loop through cart.items() to print each receipt line and
#         compute subtotal and item_count.

print("\n----- RECEIPT -----")

subtotal = 0
item_count = 0

for item, quantity in cart.items():
    price = menu[item]["price"]
    line_total = price * quantity

    print(f"{quantity} x {item.title():13} $  {line_total:.2f}")

    subtotal += line_total
    item_count += quantity


# TODO 8: Use an if-elif-else chain to choose the discount:
#         student -> STUDENT_DISCOUNT, else 5+ items -> BULK_DISCOUNT,
#         else no discount. Print subtotal, discount (only if > 0),
#         tax (on the discounted amount), and total.

if is_student:
    discount_rate = STUDENT_DISCOUNT
elif item_count >= BULK_THRESHOLD:
    discount_rate = BULK_DISCOUNT
else:
    discount_rate = 0

discount = subtotal * discount_rate
discounted_subtotal = subtotal - discount
tax = discounted_subtotal * TAX_RATE
total = discounted_subtotal + tax

print("-------------------------")
print(f"Subtotal          $ {subtotal:.2f}")

if discount > 0:
    if is_student:
        print(f"Student discount  -$ {discount:.2f}")
    else:
        print(f"Bulk discount     -$ {discount:.2f}")

print(f"Tax               $  {tax:.2f}")
print(f"TOTAL             $ {total:.2f}")


# TODO 9: Use the MODULO operator: if the whole-dollar part of the total
#         is even, print "Lucky even total — enjoy a free sticker!"

if int(total) % 2 == 0:
    print("\nLucky even total — enjoy a free sticker!")


# CHALLENGE: Ask for a 1–5 rating and use a dictionary plus .get() to
#            print a different response for each rating.

rating = input(
    "\nRate your visit 1-5 (or press Enter to skip): "
)

ratings = {
    "1": "AHHHHHHHHHHHHHHHHHHHHHHH",
    "2": "Poor",
    "3": "Meh",
    "4": "Great!",
    "5": "Amazing!"
}

if rating == "":
    pass
else:
    print(ratings.get(rating, "Please enter a rating from 1 to 5."))
