import json
import os
from datetime import datetime


class Order:
    def __init__(self, username):
        self.username = username
        self.items = []
        self.total = 0
        self.created_at = datetime.now().isoformat()

    def add_item(self, name, price):
        self.items.append((name, price))
        self.total += price

    def summary(self):
        return {
            "user": self.username,
            "items": self.items,
            "total": self.total,
            "created_at": self.created_at,
        }


ORDERS_FILE_PATH = "data/orders.json"


def load_orders():
    if not os.path.exists(ORDERS_FILE_PATH):
        return None

    with open(ORDERS_FILE_PATH, "r") as f:
        return json.load(f)


def save_order(order_data):
    orders = load_orders
