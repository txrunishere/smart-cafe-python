import json
import os


class User:
    def __init__(self, username, password, role="customer"):
        self.username = username
        self._password = password
        self.role = role

    def check_password(self, password):
        return self._password == password

    def is_admin(self):
        return self.role == "admin"


USER_FILE = "data/users.json"


# util functions
def load_users():
    if not os.path.exists(USER_FILE):
        return {}

    with open(USER_FILE, "r") as res:
        return json.load(res)


def save_user(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)


def register_user():
    users = load_users()

    username = input("Enter username: ")

    if username in users:
        print("Username already exists!")
        return None

    password = input("Enter password: ")

    users[username] = {"password": password, "role": "customer"}

    save_user(users)
    print("Register Successfully")


def login_user():
    username = input("Enter username: ")
    password = input("Enter password: ")

    users = load_users()

    if username.strip() not in users:
        print("User not exists")
        return None

    if users[username]["password"] != password.strip():
        print("Invalid password")
        return None

    print("Login Successfully")
    return User(username, password, users[username]["role"])
