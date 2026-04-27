from bank_operation import check_balance, deposit, withdraw, mini_statement
from data import account


def login():
    print("====== ATM LOGIN ======")

    pin = input("Enter your PIN: ")

    if pin == account["pin"]:
        print("\n✅ Login Successful!")
        return True
    else:
        print("❌ Wrong PIN!")
        return False

def atm_menu():
    while True:
        print("\n====== ATM MENU ======")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            mini_statement()

        elif choice == "5":
            print("\n👋 Thank you for using ATM!")
            break

        else:
            print("❌ Invalid choice!")



if login():
    atm_menu()