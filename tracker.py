# Module 6 - Laboratory 6
# Installment 7: Remembers and Never Crashes
# Author: Kevin Kyle S. Alfon
# Description: Track spending, check numeric input and save expenses between runs.


def print_banner():
    print('=' * 40)
    print("EXPENSE TRACKER".center(40))
    print("Every peso counts".center(40))
    print('=' * 40)


def print_menu():
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    print(f"\nGoodbye, {name}!")
    print('-' * 40)
    print("Made by: Kevin Kyle S. Alfon | Installment 7")
    print('=' * 40)


def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)


def size_message(amount):
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    while True:
        try:
            number = float(input(prompt).strip())
            # Reject special values such as "nan" and "inf".
            if -float("inf") < number < float("inf"):
                return number
        except ValueError:
            pass

        print("  Please enter a number, e.g. 4.50")


def load_expenses():
    expenses = []
    try:
        with open("expenses.csv", "r", encoding="utf-8") as file:
            for line in file:
                if line.strip() == "":
                    continue

                fields = line.strip().split(",")
                if len(fields) < 3:
                    continue

                item = fields[0]
                try:
                    amount = float(fields[1])
                except ValueError:
                    continue

                category = fields[2]
                # A category may contain a comma, so keep the rest of it.
                for i in range(3, len(fields)):
                    category += "," + fields[i]

                expenses.append({"item": item, "amount": amount, "category": category})

        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    with open("expenses.csv", "w", encoding="utf-8") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]
            file.write(f"{item},{amount},{category}\n")


def add_expense(expenses):
    item = input("\nItem? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    count = 0
    for expense in expenses:
        count += 1
        item = expense["item"]
        amount = expense["amount"]
        category = expense["category"]
        print(f"  {count}. {item} ({category}):\t${amount:.2f}")


def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = 0.00
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print('\n' + '-' * 40)
    print("SUMMARY")
    print(f" Expenses:\t\t{count}")
    print(f" Subtotal:\t\t${subtotal:.2f}")
    print(f" Tax ({tax_percent:.1f}%):\t\t${tax:.2f}")
    print(f" Grand total:\t\t${total:.2f}")

    if over_budget:
        print(f" Over budget by ${abs(left):.2f}!")
    elif total > budget * 0.90:
        print(f" Careful: only ${left:.2f} left.")
    else:
        print(f" Within budget. ${left:.2f} left.")

    print('-' * 40)


def main():
    choice = ""

    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"\nWelcome, {name}!")

    while choice != "4":
        print_menu()
        choice = input("\nChoose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("\n  Please choose 1, 2, 3 or 4.")


main()
