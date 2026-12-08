"""
Campus Café — Phase 3, Part B: Classes
Python Crash Course, Chapter 9

Your name: Joel Rejive

Fill in each class. Replace 'pass' with working code.
Then finish cafe_app.py, which imports these classes.
"""

TAX_RATE = 0.0925
BULK_THRESHOLD = 5
BULK_DISCOUNT = 0.10
STUDENT_DISCOUNT = 0.15


class MenuItem:
    """A single item on the café menu."""

    def __init__(self, name, price, category="food"):
        # TODO: store name, price, and category as attributes
        self.name = name
        self.price = price
        self.category = category

    def get_price(self):
        """Return the price of one of this item."""
        return self.price

    def label(self):
        """Return the name in title case, e.g. 'Bagel'."""
        return self.name.title()

    def describe(self):
        """Return a menu line like 'Bagel                  $ 3.25'."""
        return f"{self.label():<22} ${self.get_price():>5.2f}"


class Drink(MenuItem):
    """A drink is a MenuItem that also has a size (INHERITANCE)."""

    SIZE_UPCHARGE = {"small": 0.00, "medium": 0.50, "large": 1.00}

    def __init__(self, name, price, size="small"):
        # TODO: call super().__init__() with category="drink",
        #       then store size
        super().__init__(name, price, category="drink")
        self.size = size.lower()

    def get_price(self):
        """OVERRIDE: base price + the upcharge for this size."""
        return self.price + self.SIZE_UPCHARGE[self.size]

    def label(self):
        """OVERRIDE: include the size, e.g. 'Large Latte'."""
        return f"{self.size.title()} {self.name.title()}"


class Customer:
    """A café customer who earns loyalty points."""

    def __init__(self, first, last, is_student=False):
        # TODO: store first, last, is_student, and loyalty_points = 0
        self.first = first
        self.last = last
        self.is_student = is_student
        self.loyalty_points = 0

    def full_name(self):
        """Return 'First Last' in title case."""
        return f"{self.first} {self.last}".title()

    def add_points(self, dollars_spent):
        """Add 1 point per WHOLE dollar. Ignore zero or negative amounts."""
        if dollars_spent > 0:
            self.loyalty_points += int(dollars_spent)


class Order:
    """One customer's order: a list of (MenuItem, quantity) tuples."""

    def __init__(self, customer):
        # TODO: store the customer (an INSTANCE AS AN ATTRIBUTE)
        #       and an empty list called lines
        self.customer = customer
        self.lines = []

    def add_item(self, item, qty=1):
        """Append (item, qty) to lines — but only if qty > 0."""
        if qty > 0:
            self.lines.append((item, qty))

    def item_count(self):
        """Return the total number of items (add up the quantities)."""
        return sum(qty for item, qty in self.lines)

    def subtotal(self):
        """Return the sum of price * qty for every line, rounded to 2."""
        return round(sum(item.get_price() * qty for item, qty in self.lines), 2)

    def discount_rate(self):
        """Student -> 15%, else 5+ items -> 10%, else 0."""
        if self.customer.is_student:
            return STUDENT_DISCOUNT
        if self.item_count() >= BULK_THRESHOLD:
            return BULK_DISCOUNT
        return 0.0

    def discount(self):
        return round(self.subtotal() * self.discount_rate(), 2)

    def tax(self):
        """Tax on (subtotal - discount), rounded to 2."""
        return round((self.subtotal() - self.discount()) * TAX_RATE, 2)

    def total(self):
        return round(self.subtotal() - self.discount() + self.tax(), 2)

    def receipt(self):
        """RETURN (don't print) the receipt as one string.
        Build a list of lines, then return "\\n".join(lines)."""
        lines = [
            f"Campus Café Receipt",
            f"Customer: {self.customer.full_name()}",
            "-" * 38
        ]
        for item, qty in self.lines:
            lines.append(f"{item.label():<22} x{qty:<3} ${item.get_price() * qty:>6.2f}")
        lines.extend([
            "-" * 38,
            f"{'Subtotal:':<27} ${self.subtotal():>7.2f}",
            f"{'Discount:':<27} -${self.discount():>6.2f}",
            f"{'Tax:':<27} ${self.tax():>7.2f}",
            f"{'Total:':<27} ${self.total():>7.2f}"
        ])
        return "\n".join(lines)
