import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, 'r') as file:
        return json.load(file)

def save_expenses(expenses):
    with open(FILE_NAME, 'w') as file:
        json.dump(expenses, file, indent=4)


def main():
    while True:
        print("\n--- Simple Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Spend")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            desc = input("What did you buy? ")
            amount  = float(input("How much did it cost"))

            expenses = load_expenses()
            expenses.append({"Description": desc, "amount": amount})
            save_expenses(expenses)
            print("Saved!")
        
        elif choice == "2":
            expenses = load_expenses()
            if not expenses:
                print("No expenses yet.")
            else:
                print("\n --- Your Expenses ---")
                for item in expenses:
                    print(f"- {item['Description']}: ${item['amount']:.2f}")

        elif choice == "3":
            expenses = load_expenses()
            total = sum(item['amount'] for item in expenses)
            print(f"\n Total Spent So far: Rs{total:.2f}")

        elif choice == "4":
            print("GoodBye!")
            break

        else:
            print("Invalid Option. Try Again.")


if __name__ == "__main__":
    main()
