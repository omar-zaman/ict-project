# Simple ATM Simulator

# Each account is a list. These numbers are the positions inside that list.
NAME = 0
CARD = 1
PIN = 2
BALANCE = 3
BLOCKED = 4
HISTORY = 5         # list of transactions, each one is [type, amount]
HISTORY_COUNT = 6   # how many transactions are in the history

TOTAL_ACCOUNTS = 2
WITHDRAWAL_LIMIT = 25000

BILL_COMPANIES = ("K-Electric", "LESCO", "SNGPL", "PTCL")


# ---------- Helper functions ----------

def show_title(title):
    print()
    print("====================================")
    print("  ", title)
    print("====================================")


def find_account(accounts, card):
    # Returns the position of the account, or -1 if it is not found
    i = 0
    while i < TOTAL_ACCOUNTS:
        if accounts[i][CARD] == card:
            return i
        i = i + 1
    return -1


def add_history(account, kind, amount):
    account[HISTORY].append([kind, amount])
    account[HISTORY_COUNT] = account[HISTORY_COUNT] + 1


def take_money(account, kind, amount):
    # Returns True if the money was taken, otherwise False
    if amount <= 0:
        print("Amount must be more than zero.")
        return False
    if amount > account[BALANCE]:
        print("Insufficient balance.")
        return False

    account[BALANCE] = account[BALANCE] - amount
    add_history(account, kind, amount)
    print("Transaction successful.")
    print("Remaining balance: Rs.", account[BALANCE])
    return True


def show_notes(amount):
    # Counts the notes by taking them away from the amount one by one
    notes_5000 = 0
    notes_1000 = 0
    notes_500 = 0

    while amount >= 5000:
        amount = amount - 5000
        notes_5000 = notes_5000 + 1
    while amount >= 1000:
        amount = amount - 1000
        notes_1000 = notes_1000 + 1
    while amount >= 500:
        amount = amount - 500
        notes_500 = notes_500 + 1

    print("Please collect your cash:")
    print("Rs. 5000 notes:", notes_5000)
    print("Rs. 1000 notes:", notes_1000)
    print("Rs. 500 notes :", notes_500)


# ---------- Menu options ----------

def withdraw(account, amount):
    if amount > WITHDRAWAL_LIMIT:
        print("You can withdraw up to Rs.", WITHDRAWAL_LIMIT, "at a time.")
        return
    if amount % 500 != 0:
        print("Amount must be a multiple of 500.")
        return

    if take_money(account, "Cash Withdrawal", amount):
        show_notes(amount)


def fast_cash(account):
    print("1. Rs. 1000")
    print("2. Rs. 5000")
    print("3. Rs. 10000")
    print("4. Rs. 20000")
    choice = input("Select an amount: ")

    if choice == "1":
        withdraw(account, 1000)
    elif choice == "2":
        withdraw(account, 5000)
    elif choice == "3":
        withdraw(account, 10000)
    elif choice == "4":
        withdraw(account, 20000)
    else:
        print("Invalid option.")


def transfer(accounts, account):
    card = input("Enter receiver's card number: ")
    position = find_account(accounts, card)

    if position == -1:
        print("Account not found.")
        return
    if card == account[CARD]:
        print("You cannot send money to yourself.")
        return

    receiver = accounts[position]
    print("Receiver:", receiver[NAME])
    amount = int(input("Enter amount: Rs. "))

    if take_money(account, "Money Sent", amount):
        receiver[BALANCE] = receiver[BALANCE] + amount
        add_history(receiver, "Money Received", amount)


def pay_bill(account):
    print("1.", BILL_COMPANIES[0])
    print("2.", BILL_COMPANIES[1])
    print("3.", BILL_COMPANIES[2])
    print("4.", BILL_COMPANIES[3])
    choice = input("Select a company: ")

    if choice == "1":
        company = BILL_COMPANIES[0]
    elif choice == "2":
        company = BILL_COMPANIES[1]
    elif choice == "3":
        company = BILL_COMPANIES[2]
    elif choice == "4":
        company = BILL_COMPANIES[3]
    else:
        print("Invalid option.")
        return

    amount = int(input("Enter bill amount: Rs. "))
    take_money(account, company + " Bill", amount)


def show_statement(account):
    if account[HISTORY_COUNT] == 0:
        print("No transactions yet.")

    i = 0
    while i < account[HISTORY_COUNT]:
        transaction = account[HISTORY][i]
        print(transaction[0], "- Rs.", transaction[1])
        i = i + 1

    print("Balance: Rs.", account[BALANCE])


def change_pin(account):
    old_pin = int(input("Enter current PIN: "))
    if old_pin != account[PIN]:
        print("Incorrect PIN.")
        return

    new_pin = int(input("Enter new PIN: "))
    if new_pin < 1000 or new_pin > 9999:
        print("PIN must be 4 digits and cannot start with 0.")
        return

    account[PIN] = new_pin
    print("PIN changed successfully.")


# ---------- Login and main menu ----------

def login(account):
    # Returns True if the PIN is correct. Three wrong PINs block the card.
    attempts = 3
    while attempts > 0:
        pin = int(input("Enter your PIN: "))
        if pin == account[PIN]:
            return True
        attempts = attempts - 1
        print("Incorrect PIN. Attempts left:", attempts)

    account[BLOCKED] = True
    return False


def show_menu(accounts, account):
    while True:
        show_title("Welcome, " + account[NAME])
        print("1. Fast Cash")
        print("2. Cash Withdrawal")
        print("3. Balance Inquiry")
        print("4. Funds Transfer")
        print("5. Bill Payment")
        print("6. Mini Statement")
        print("7. Change PIN")
        print("0. Exit")
        choice = input("Select an option: ")
        print()

        if choice == "1":
            fast_cash(account)
        elif choice == "2":
            amount = int(input("Enter amount: Rs. "))
            # Zero and minus amounts are checked inside take_money
            withdraw(account, amount)
        elif choice == "3":
            print("Your balance is Rs.", account[BALANCE])
        elif choice == "4":
            transfer(accounts, account)
        elif choice == "5":
            pay_bill(account)
        elif choice == "6":
            show_statement(account)
        elif choice == "7":
            change_pin(account)
        elif choice == "0":
            print("Please take your card. Shukriya!")
            break
        else:
            print("Invalid option.")


def start_atm():
    # name, card number, PIN, balance, blocked, history, history count
    accounts = [
        ["Ali Khan", "1111", 1234, 85000, False, [], 0],
        ["Ayesha Ahmed", "2222", 4321, 150000, False, [], 0]
    ]

    while True:
        show_title("PAK DEMO BANK ATM")
        print("Assalam-o-Alaikum!")
        card = input("Enter card number (or 0 to quit): ")

        if card == "0":
            print("Allah Hafiz!")
            break

        position = find_account(accounts, card)
        if position == -1:
            print("Card not found.")
            continue

        account = accounts[position]
        if not account[BLOCKED] and login(account):
            show_menu(accounts, account)

        if account[BLOCKED]:
            print("Your card is blocked. Please contact your bank.")


start_atm()
