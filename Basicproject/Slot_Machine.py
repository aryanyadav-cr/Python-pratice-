#Python Slot machine
import random
def spin_row():
    Symbole = ['🍒', '🍉', '🍋', '🔔', '⭐']
    result = []

    return [random.choice(Symbole) for row in range(3)]

def print_row(row):
    print("-----------")
    print("||".join(row))
    print("-----------")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:

        if row[0] == '🍒':
            return bet * 3

        elif row[0] == '🍉':
            return bet * 4

        elif row[0] == '🍋':
            return bet * 5

        elif row[0] == '🔔':
            return bet * 10

        elif row[0] == '⭐':
            return bet * 20

    return 0

def main():
    balance = 100
    print("-------------------------")
    print("Welcome to python slot!!")
    print("Symobls:🍒 🍉 🍋 🔔 ⭐")
    print("--------------------------")

    while balance > 0:
        print(f"Current Balance: {balance}")
        bet = input("Enter your bet: ")

        if not bet.isdigit():
            print("Invalid Digit!")
            continue

        bet = int(bet)

        if bet > balance:
            print("Insufficient Balance")
            continue

        if bet <= 0:
            print("Bet must be greater than 0")
            continue

        balance -= bet

        row = spin_row()
        print("----Spining----")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"🎉 You won ${payout}!")
        else:
            print("😢 Sorry, you lost!")

        # Add payout to balance
        balance += payout


    print("\n************************")
    print("       GAME OVER")
    print("************************")

if __name__ == '__main__':
    main()