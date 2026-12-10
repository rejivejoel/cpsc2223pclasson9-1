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
        self.name = name
        self.price = price
        self.category = category

    def get_price(self):
        return self.price

    def label(self):
        return self.name.title()

    def describe(self):
        """Return a menu line like 'Bagel                  $ 3.25'."""
        return f"{self.label():<22} ${self.get_price():>5.2f}"


class Drink(MenuItem):
    """A drink is a MenuItem that also has a size (INHERITANCE)."""

    SIZE_UPCHARGE = {"small": 0.00, "medium": 0.50, "large": 1.00}

    def __init__(self, name, price, size="small"):
        super().__init__(name, price, category="drink")
        self.size = size

    def get_price(self):
        return self.price + self.SIZE_UPCHARGE[self.size]

    def label(self):
        return self.size.title() + " " + self.name.title()


class Customer:
    """A café customer who earns loyalty points."""

    def __init__(self, first, last, is_student=False):
        self.first = first
        self.last = last
        self.is_student = is_student
        self.loyalty_points = 0

    def full_name(self):
        return self.first.title() + " " + self.last.title()

    def add_points(self, dollars_spent):
        if dollars_spent > 0:
            self.loyalty_points += int(dollars_spent)


class Order:
    """One customer's order: a list of (MenuItem, quantity) tuples."""

    def __init__(self, customer):
        self.customer = customer
        self.lines = []

    def add_item(self, item, qty=1):
        if qty > 0:
            self.lines.append((item, qty))

    def item_count(self):
        total = 0
        for item, qty in self.lines:
            total += qty
        return total

    def subtotal(self):
        total = 0
        for item, qty in self.lines:
            total += item.get_price() * qty
        return round(total, 2)

    def discount_rate(self):
        if self.customer.is_student:
            return STUDENT_DISCOUNT
        elif self.item_count() >= BULK_THRESHOLD:
            return BULK_DISCOUNT
        return 0.0

    def discount(self):
        return round(self.subtotal() * self.discount_rate(), 2)

    def tax(self):
        return round((self.subtotal() - self.discount()) * TAX_RATE, 2)

    def total(self):
        return round(self.subtotal() - self.discount() + self.tax(), 2)

    def receipt(self):
        lines = []
        lines.append(f"----- RECEIPT for {self.customer.full_name()} -----")
        for item, qty in self.lines:
            price = item.get_price() * qty
            lines.append(f"{qty} x {item.label():<22} $ {price:>5.2f}")
        lines.append("--------------------------------")
        lines.append(f"{'Subtotal':<27} $ {self.subtotal():>5.2f}")
        if self.discount() > 0:
            lines.append(f"{'Discount':<27} -$ {self.discount():>4.2f}")
        lines.append(f"{'Tax':<27} $ {self.tax():>5.2f}")
        lines.append(f"{'TOTAL':<27} $ {self.total():>5.2f}")
        return "\n".join(lines)