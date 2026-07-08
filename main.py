from menu import view_menu
from users import login_user, register_user


def main_menu():
    print("\n Welcome to Smart Café")
    print("1. Register")
    print("2. Login")
    print("3. Exit")


def main():
    while True:
        main_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            register_user()

        elif choice == "2":
            user = login_user()
            if user:
                print(f"\nWelcome {user.username}")
                view_menu()

        elif choice == "3":
            print("Thank you! Goodbye 👋")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
