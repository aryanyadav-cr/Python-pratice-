# Python Banking Program

balance = 0
is_running = True


def showbalance():
    print(f"Your balance is: {balance}")


def Withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        print("Insufficient balance.")
        return 0
    balance -= amount
    print(f"Withdrawn: {amount}")
    return amount


def deposite():
    global balance
    amount = float(input("Enter amount to deposit: "))
    balance += amount
    print(f"Deposited: {amount}")
    return amount


while is_running:
    print("Welcome to Bank")
    print("1. Check the balance")
    print("2. Deposit an amount")
    print("3. Withdraw an amount")
    print("4. Exit")

    user = int(input("Enter your choice (1 to 4): "))

    if user == 1:
        showbalance()
    elif user == 2:
        deposite()
    elif user == 3:
        Withdraw()
    elif user == 4:
        is_running = False
    else:
        print("Invalid choice!")

print("Thankyou for banking with us")