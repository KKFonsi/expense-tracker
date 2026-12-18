# Module 5 - Laboratory 6
# Installment 6: Every Job a Function
# Author: Kevin Kyle S. Alfon
# Description: Store expenses in a list and use functions to manage the tracker.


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
    print("Made by: Kevin Kyle S. Alfon | Installment 6")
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


def add_expense(expenses):
    item = input("\nItem? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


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
        print(f"  {count}. {item} ({category}):\t${amount:.1f}")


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
    print(f" Subtotal:\t\t${subtotal:.1f}")
    print(f" Tax ({tax_percent:.1f}%):\t\t${tax:.1f}")
    print(f" Grand total:\t\t${total:.1f}")

    if over_budget:
        print(f" Over budget by ${abs(left):.1f}!")
    elif total > budget * 0.90:
        print(f" Careful: only ${left:.1f} left.")
    else:
        print(f" Within budget. ${left:.1f} left.")

    print('-' * 40)


def main():
    expenses = []
    choice = ""

    print_banner()
    name = input("\nWelcome, what should we call you? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget ($)? "))
    print(f"\nWelcome, {name}!")

    while choice != "4":
        print_menu()
        choice = input("\nChoose 1-4: ")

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
