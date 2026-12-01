"""
Campus Café — Phase 1: Menu Board & Receipt Basics
Python Crash Course, Chapters 1–4

Your name: Joel Rejive
Date: 12/01/2026

Complete each TODO in order. Run the file after every step!
"""

# ---------------------------------------------------------------
# PART 1 — Chapter 2: Variables, strings, numbers
# ---------------------------------------------------------------
CAFE_NAME = "  campus café  "     # messy on purpose
TAX_RATE = 0.0925

# TODO 1: Make a variable cafe_name that removes the extra spaces from
#         CAFE_NAME and puts it in title case. Print "Welcome to <name>!"
#         using an f-string.

cafe_name = CAFE_NAME.strip().title()
print(f"Welcome to {cafe_name}!")

# TODO 2: Print the tax rate as a percentage, e.g. "Tax rate is 9.25%."
print(f"Today's tax rate is {TAX_RATE:.2%}.")

# TODO 3: Create a constant MAX_DAILY_ORDERS equal to one thousand,
#         written with an underscore. Print it in a sentence.
MAX_DAILY_ORDERS = 1000
print(f"We can serve up to {MAX_DAILY_ORDERS} orders a day.")

# TODO 4: Use multiple assignment to set open_hour and close_hour to 7 and 19
#         on ONE line. Print how many hours the café is open.
open_hour, close_hour = 7, 19
print(f"\nOpen {open_hour}:00 to {close_hour}:00 ({close_hour - open_hour} hours)")

# TODO 5: The register sends codes like "item-latte". Use removeprefix()
#         to print just "latte".
raw_code = "item-latte"
print(f"\nRegister code '{raw_code}' -> '{raw_code.removeprefix('item-')}'")

# ---------------------------------------------------------------
# PART 2 — Chapter 3: Lists
# ---------------------------------------------------------------
menu_items = ["latte", "drip coffee", "bagel", "muffin", "chai tea"]
menu_prices = [4.75, 2.50, 3.25, 3.00, 4.25]   # same order as menu_items

# TODO 6: Print the first and the last menu item in title case
#         (use a negative index for the last one).
print(f"\nFirst item: {menu_items[0].title()}")
print(f"Last item:  {menu_items[-1].title()}")

# TODO 7: append() "iced tea" ($3.50) to the end of BOTH lists.
menu_items.append("iced tea")
menu_prices.append(3.50)

# TODO 8: insert() "espresso" ($3.00) at the front of BOTH lists.
menu_items.insert(0, "espresso")
menu_prices.insert(0, 3.00)

# TODO 9: We are out of muffins. Find its index with .index(), then
#         remove() it from menu_items and del its price from menu_prices.
muffin_index = menu_items.index("muffin")
menu_items.remove("muffin")
del menu_prices[muffin_index]

# TODO 10: pop() the last item off both lists and print
#          "Discontinued: Iced Tea ($3.50)".
discontinued_item = menu_items.pop()
discontinued_price = menu_prices.pop()
print(f"Discontinued: {discontinued_item.title()} (${discontinued_price:.2f})")

# TODO 11: Print the menu sorted alphabetically using sorted(), then print
#          the original list to prove it did not change. Print len().
print(f"Menu now has {len(menu_items)} items.")

# ---------------------------------------------------------------
# PART 3 — Chapter 4: Working with lists
# ---------------------------------------------------------------

# TODO 12: Use a for loop with range(len(menu_items)) to print a numbered
#          menu board like:   1. Espresso        $ 3.00
#          Hint: f"{text:<15}" pads text to 15 characters; f"{num:>5.2f}"
print("\n===== CAMPUS CAFÉ MENU =====")
for index in range(len(menu_items)):
    print(f"{index + 1}. {menu_items[index].title():<15} $ {menu_prices[index]:.2f}")

# TODO 13: Print the cheapest, priciest, and average price using
#          min(), max(), sum(), and len().
print(f"\nCheapest item price:  ${min(menu_prices):.2f}")
print(f"Priciest item price:  ${max(menu_prices):.2f}")
print(f"Average price:        ${sum(menu_prices) / len(menu_prices):.2f}")

# TODO 14: Use a LIST COMPREHENSION to make prices_with_tax
#          (round each to 2 decimals). Print it.
prices_with_tax = [round(price * (1 + TAX_RATE), 2) for price in menu_prices]
print(f"\nPrices with tax: {prices_with_tax}")

# TODO 15: Use a SLICE to print today's top 3 picks (the first 3 items).
top_picks = [item.title() for item in menu_items[:3]]
print(f"Today's top picks: {top_picks}")

# TODO 16: Copy menu_items into weekend_menu using a slice, append
#          "pancakes" to weekend_menu only, and print both lists.
weekend_menu = menu_items[:]
weekend_menu.append("pancakes")

# TODO 17: Create a TUPLE named SIZES with "small", "medium", "large"
#          and a tuple STORE_HOURS with "7:00 AM", "7:00 PM". Print them.
#          (Try changing SIZES[0] — what error do you get? Then delete that line.)
SIZES = ("small", "medium", "large")
STORE_HOURS = ("7:00 AM", "7:00 PM")

print("\n...")

# ---------------------------------------------------------------
# PART 4 — Put it together: a receipt
# ---------------------------------------------------------------
order = ["latte", "bagel", "latte"]

# TODO 18: Loop through order. For each item, look up its price
#          (hint: menu_prices[menu_items.index(item)]), print the line,
#          and add it to a running subtotal. Then print the subtotal,
#          tax, and total, each formatted to 2 decimal places.
subtotal = 0

print("\n----- RECEIPT -----")

for item in order:
    item_price = menu_prices[menu_items.index(item)]
    print(f"{item.title():<15} $ {item_price:>5.2f}")
    subtotal += item_price

tax = subtotal * TAX_RATE
total = subtotal + tax

print("-----------------------")
print(f"{'Subtotal':<15} ${subtotal:>6.2f}")
print(f"{'Tax':<15} ${tax:>6.2f}")
print(f"{'TOTAL':<15} ${total:>6.2f}")
