"""
Campus Café — Phase 4: Saving and loading data
Python Crash Course, Chapter 10

Your name:

Copy cafe.py and cafe_app.py from your Phase 3 folder into this folder,
then complete these functions. Replace each 'pass' with working code.
"""

import json
from pathlib import Path

DEFAULT_MENU = {
    "drinks": {"drip coffee": 2.50},
    "food": {"bagel": 3.25},
}


def load_menu(path):
    """Read the menu from a JSON file and RETURN it as a dictionary.

    Use try / except / else:
      - FileNotFoundError  -> print a warning, return DEFAULT_MENU
      - json.JSONDecodeError -> print a warning, return DEFAULT_MENU
      - else -> return the menu you loaded
    """
    path = Path(path)
    try:
        menu = json.loads(path.read_text())
    except FileNotFoundError:
        print(f"Warning: {path.name} not found. Using the default menu.")
        return DEFAULT_MENU
    except json.JSONDecodeError:
        print(f"Warning: {path.name} contains invalid JSON. Using the default menu.")
        return DEFAULT_MENU
    else:
        return menu


def load_loyalty(path):
    """RETURN a dictionary of 'First Last' -> points.
    If the file doesn't exist yet (use path.exists()), return {}.
    If the JSON is broken, return {}."""
    if not path.exists():
        return {}
    try:
        loyalty = json.loads(path.read_text())
    except (json.JSONDecodeError, OSError):
        return {}
    else:
        return loyalty if isinstance(loyalty, dict) else {}


def save_loyalty(path, loyalty):
    """Write the loyalty dictionary to path with json.dumps(..., indent=4)
    and Path.write_text()."""
    Path(path).write_text(json.dumps(loyalty, indent=4))


def order_to_dict(order):
    """json can't store Order objects. RETURN a plain dictionary:
    {"customer": "Ada Lovelace",
     "items": [{"name": "latte", "qty": 2, "each": 5.75}, ...],
     "total": 19.67}
    """
    items = []
    for item, qty in order.lines:
        items.append({"name": item.name, "qty": qty, "each": round(item.get_price(), 2)})
    return {
        "customer": order.customer.full_name(),
        "items": items,
        "total": order.total(),
    }


def save_order(path, order):
    """APPEND one order to the history file (a JSON list).
    1. Try to load the existing list. If the file is missing or broken,
       fail SILENTLY (use 'pass') and start with an empty list.
    2. Append order_to_dict(order).
    3. Write the whole list back to the file.
    4. RETURN how many orders are now in the history."""
    path = Path(path)
    history = []
    try:
        history = json.loads(path.read_text())
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        pass
    if not isinstance(history, list):
        history = []
    history.append(order_to_dict(order))
    path.write_text(json.dumps(history, indent=4))
    return len(history)


def load_history(path):
    """RETURN the list of past orders, or [] if there is no valid file."""
    try:
        history = json.loads(Path(path).read_text())
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []
    return history if isinstance(history, list) else []
