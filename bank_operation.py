

from data import account



def check_balance():
    print("\n💰 Your Current Balance is:", account["balance"])



def deposit():
    amount = int(input("Enter amount to deposit: "))

    if amount > 0:
        account["balance"] += amount
        print(f"\n✅ ₹{amount} deposited successfully!")
    else:
        print("❌ Invalid amount!")


def withdraw():
    amount = int(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("❌ Invalid amount!")

    elif amount > account["balance"]:
        print("❌ Insufficient balance!")

    else:
        account["balance"] -= amount
        print(f"\n✅ ₹{amount} withdrawn successfully!")



def mini_statement():
    print("\n📄 ACCOUNT DETAILS")
    print("-" * 30)
    print("Name:", account["user"])
    print("Balance:", account["balance"])
    print("-" * 30)