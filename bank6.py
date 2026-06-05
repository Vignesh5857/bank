
users = []
account_numbers = set()
details = {}

u_name = [
    [("Akash", 1002), {"Balance": 1000, "Password": 2026, "Acc_type": "Savings"}],
    [("Prakash", 1003), {"Balance": 1000, "Password": 1926, "Acc_type": "Savings"}],
    [("Ramesh", 1004), {"Balance": 1000, "Password": 2020, "Acc_type": "Savings"}]
]

account_numbers.update([1002, 1003, 1004])


# ---------------- USER FUNCTIONS ----------------

def view_balance(data):
    print("\nYour balance is:", data["Balance"])

    with open("hii.txt", "a") as file:
        file.write(f"Balance Checked : {data['Balance']}\n")


def withdraw_amount(data):
    amt = int(input("\nEnter amount to withdraw: "))

    if amt <= data["Balance"]:
        data["Balance"] -= amt
        print("Withdraw successful")

        with open("hii.txt", "a") as file:
            file.write(f"Withdraw Amount : {amt}\n")

    else:
        print("Insufficient balance")


def deposit_amount(data):
    amt = int(input("\nEnter amount to deposit: "))

    data["Balance"] += amt
    print("Deposit successful")

    with open("hii.txt", "a") as file:
        file.write(f"Deposit Amount : {amt}\n")


def user_menu(data):

    while True:

        print("\n1. View Balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            view_balance(data)

        elif ch == 2:
            withdraw_amount(data)

        elif ch == 3:
            deposit_amount(data)

        elif ch == 4:
            print("Thank You")
            break
        else:
            print("Invalid choice")


def user_login(name, password):

    for user in u_name:

        info, data = user

        username = info[0]

        if username == name and data["Password"] == password:
            print("\nLogin Successful")
            user_menu(data)
            return True

    return False


# -- ADMIN FUNCTIONS --

def create_account():

    name = input("Enter name: ")
    acc_num = int(input("Enter account number: "))

    if acc_num in account_numbers:
        print("Account already exists")
        return

    mobile = input("Enter mobile: ")
    adhaar = input("Enter Aadhaar: ")
    place = input("Enter place: ")
    acc_type = input("Enter account type: ")
    password = int(input("Create password: "))
    balance = int(input("Initial deposit: "))

    u_name.append([
        (name, acc_num),
        {
            "Balance": balance,
            "Password": password,
            "Acc_type": acc_type
        }
    ])

    account_numbers.add(acc_num)

    details[acc_num] = (mobile, adhaar, place)

    with open("hii.txt", "a") as file:
        file.write(
            f"Name: {name}, "
            f"Account: {acc_num}, "
            f"Balance: {balance},"
            f"Type: {acc_type}\n"
        )

    print("Account created successfully")


def view_all_users():

    for user in u_name:

        info, data = user

        print("\nName:", info[0])
        print("Account No:", info[1])
        print("Balance:", data["Balance"])
        print("Type:", data["Acc_type"])

        if info[1] in details:

            mobile, adhaar, place = details[info[1]]

            print("Mobile:", mobile)
            print("Aadhaar:", adhaar)
            print("Place:", place)


def admin_menu():

    while True:

        print("\n1. Create Account")
        print("2. View Users")
        print("3. Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            create_account()

        elif ch == 2:
            view_all_users()

        elif ch == 3:
            break

        else:
            print("Invalid choice")


def admin_login():

    user = input("Enter admin username: ")
    pwd = input("Enter admin password: ")

    if user == "admin" and pwd == "bank":
        print("\nAdmin Login Successful")
        admin_menu()

    else:
        print("Invalid admin credentials")


# -- MAIN --

def main():

    while True:

        print("\n===== BANK SYSTEM =====")
        print("1. User Login")
        print("2. Admin Login")
        print("3. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:

            name = input("Enter username: ")
            password = int(input("Enter password: "))

            if not user_login(name, password):
                print("Invalid user credentials")

        elif choice == 2:
            admin_login()

        elif choice == 3:
            print("Program Closed")
            break

        else:
            print("Invalid choice")


main()