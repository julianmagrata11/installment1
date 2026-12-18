
# Laboratory 6 - Installment 7: remembers and never crashes
# Author: Julian A. Magrata

def print_banner():
    """Display the program banner."""
    print("=" * 40)
    print("          EXPENSE TRACKER")
    print("          Know Your Expenses")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("    [1] Add an expense")
    print("    [2] View all expenses")
    print("    [3] Show total spent")
    print("    [4] Exit")


def print_footer(name):
    """Display the program footer."""
    print("----------------------------------------")
    print(f"Made by: {name} | Installment 7")
    print("========================================")


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message based on expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            number = float(input(prompt).strip())
            return number
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load saved expenses from expenses.csv."""
    expenses = []

    try:
        with open("expenses.csv", "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = line.split(",")

                if len(parts) != 3:
                    continue

                try:
                    amount = float(parts[1].strip())

                    expense = {
                        "item": parts[0].strip().replace(",", ""),
                        "amount": amount,
                        "category": parts[2].strip().lower()
                    }

                    if expense["item"] == "" or expense["category"] == "":
                        continue

                    expenses.append(expense)

                except ValueError:
                    continue

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expenses to expenses.csv."""
    with open("expenses.csv", "w", encoding="utf-8") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )


def add_expense(expenses):
    """Ask for expense details and add them to the list."""

    while True:
        item = input("Item? ").strip().replace(",", "")

        if item:
            break

        print("  Item cannot be blank. Please try again.")

    amount = ask_number("Amount? ")

    while True:
        category = input("Category? ").strip().lower()

        if category:
            break

        print("  Category cannot be blank. Please try again.")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)

    print(f"  {size_message(amount)}")
    print("  Expense saved successfully!")


def show_expenses(expenses):
    """Display all saved expenses."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            f"  {index}. {expense['item']} "
            f"({expense['category']}):\t"
            f"${expense['amount']:.2f}"
        )


def show_total(expenses, tax_percent, budget):
    """Calculate and display expense totals and budget verdict."""
    subtotal = 0

    for expense in expenses:
        subtotal += expense["amount"]

    count = len(expenses)
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    remaining = budget - grand_total

    print(f"Expenses:     {count}")
    print(f"Subtotal:     ${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%): ${tax:.2f}")
    print(f"Grand total:  ${grand_total:.2f}")

    if remaining < 0:
        print(f"Over budget by ${abs(remaining):.2f}!")
    elif grand_total > budget * 0.90:
        print(f"Careful: only ${remaining:.2f} left.")
    else:
        print(f"Within budget. ${remaining:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer("Julian A. Magrata")
            break

        else:
            print("Please choose 1, 2, 3 or 4.")


main()
