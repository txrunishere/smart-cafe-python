import json
import os


class Beverage:
    def __init__(self, name, price) -> None:
        self.name = name
        self.price = price

    def prepare(self):
        return "Preparing Beverage..."


class MasalaChai(Beverage):
    def prepare(self):
        return "Adding ginger, clove, cardamom, milk"


class GreenTea(Beverage):
    def prepare(self):
        return "Steeping green tea leaves"


class BlackTea(Beverage):
    def prepare(self):
        return "Brewing strong black tea"


MENU_FILE = "data/menu.json"


def load_menu():
    if not os.path.exists(MENU_FILE):
        return {}

    with open(MENU_FILE, "r") as f:
        return json.load(f)


def save_menu(menu: dict):
    with open(MENU_FILE, "w") as f:
        json.dump(menu, f, indent=4)


def add_menu_item():
    menu = load_menu()

    name = input("Item name: ")
    price = float(input("Price: "))

    menu[name] = price
    save_menu(menu)

    print("Item added successfully")


def view_menu():
    menu = load_menu()

    if not menu:
        print("Menu is empty")
        return

    print("\n Menu")

    for i, (item_name, price) in enumerate(menu.items(), start=1):
        print(f"{i}. {item_name} - ₹{price}")
