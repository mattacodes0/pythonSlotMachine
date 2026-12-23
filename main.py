# Python Slot Machine



import random as rnd
import time



symbols = ['🍒','🍋','🍉','⭐','🔔']
result = []

balance = 10
prize = 0
bet = 0
is_running = True



def check_symbols(result):
    if result[0] == result[1] == result[2]:
        return 100
    elif (result[0] == result[1] or
          result[1] == result[2] or
          result[2] == result[0]):
        return 20
    else:
        return 0

def start_slot():
    result.clear()
    print("****************")
    for symbol in range(3):
        _symbols = rnd.choice(symbols)
        result.append(_symbols)
        print(_symbols, end=" ")
        if symbol < 2:
            print(end=" | ")
    print()
    print("****************")

def show_balance():
    print(f"Balance: ${balance:.2f}")

def place_bet(balance):
    bet = input("Enter your bet: ")
    if bet.isdigit():
        bet = int(bet)
        if bet > balance:
            print("Your bet is greater than your balance")
            return 0
        elif bet <= 0:
            print("Your bet cannot be less than 0")
            return 0
        elif balance <= 0:
            print("Your balance is 0")
            return 0
        else:
            print("Spinning...")
            time.sleep(2)
            start_slot()
            return bet
    else:
        print("Please enter a number")
        return 0


while is_running:
    if balance <= 0:
        print("Your balance is 0")
        break

    print("*********************************************")
    print("     Welcome to Python Slot Machine Game     ")
    print("     Symbols: "," ".join(symbols))
    print("*********************************************")

    show_balance()
    bet = place_bet(balance)

    if bet == 0:
        continue

    balance -= bet
    prize = check_symbols(result)
    if prize > 0:
        balance += prize
        print(f"Your prize is ${prize:.2f}.")
    else:
        print(f"Sorry, you lost this round.")
    choice = str(input("Do you want to play again? (y/n): ")).lower()

    if choice == "n":
        print("Thank you for playing!")
        is_running = False