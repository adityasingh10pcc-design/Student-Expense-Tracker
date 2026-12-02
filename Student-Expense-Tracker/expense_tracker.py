import json
import os

DATA_FILE = "expenses.json"


# -----------------------------
# LOAD DATA
# -----------------------------
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    return {
        "budget": 0,
        "expenses": []
    }


# -----------------------------
# SAVE DATA
# -----------------------------
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# -----------------------------
# SET BUDGET
# -----------------------------
def set_budget(data):
    budget = float(input("\nEnter your monthly budget: ₹"))

    data["budget"] = budget
    save_data(data)

    print(f"\n✅ Monthly budget set to ₹{budget:.2f}")


# -----------------------------
# ADD EXPENSE
# -----------------------------
def add_expense(data):

    name = input("\nEnter expense name: ")

    try:
        amount = float(input("Enter amount: ₹"))
    except ValueError:
        print("❌ Please enter a valid amount.")
        return

    print("\nCategories")
    print("1. 🍔 Food")
    print("2. 🚌 Transport")
    print("3. 📚 Education")
    print("4. 🎮 Entertainment")
    print("5. 🛍️ Shopping")
    print("6. 📱 Recharge")
    print("7. 🏠 Hostel")
    print("8. Other")

    choice = input("\nChoose category: ")

    categories = {
        "1": "Food",
        "2": "Transport",
        "3": "Education",
        "4": "Entertainment",
        "5": "Shopping",
        "6": "Recharge",
        "7": "Hostel",
        "8": "Other"
    }

    category = categories.get(choice, "Other")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    data["expenses"].append(expense)

    save_data(data)

    print("\n✅ Expense added successfully!")

    show_balance(data)


# -----------------------------
# CALCULATE TOTAL
# -----------------------------
def get_total(data):

    total = 0

    for expense in data["expenses"]:
        total += expense["amount"]

    return total


# -----------------------------
# SHOW BALANCE
# -----------------------------
def show_balance(data):

    total = get_total(data)
    budget = data["budget"]

    print("\n========== BALANCE ==========")

    print(f"💰 Budget:     ₹{budget:.2f}")
    print(f"💸 Spent:      ₹{total:.2f}")
    print(f"🟢 Remaining:  ₹{budget - total:.2f}")

    if budget > 0:

        percentage = (total / budget) * 100

        print(f"📊 Used:       {percentage:.1f}%")

        if percentage >= 100:
            print("🚨 WARNING: You have exceeded your budget!")

        elif percentage >= 80:
            print("⚠️ WARNING: You have used more than 80% of your budget!")

        elif percentage >= 50:
            print("💡 You have used more than half of your budget.")

    print("============================")


# -----------------------------
# VIEW EXPENSES
# -----------------------------
def view_expenses(data):

    expenses = data["expenses"]

    if len(expenses) == 0:
        print("\n📭 No expenses recorded.")
        return

    print("\n========== EXPENSES ==========")

    for i, expense in enumerate(expenses, start=1):

        print(
            f"{i}. {expense['name']} | "
            f"₹{expense['amount']:.2f} | "
            f"{expense['category']}"
        )

    print("==============================")


# -----------------------------
# CATEGORY SUMMARY
# -----------------------------
def category_summary(data):

    if len(data["expenses"]) == 0:
        print("\n📭 No expenses recorded.")
        return

    categories = {}

    for expense in data["expenses"]:

        category = expense["category"]
        amount = expense["amount"]

        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    print("\n====== CATEGORY SUMMARY ======")

    for category, amount in categories.items():

        print(f"{category}: ₹{amount:.2f}")

    print("==============================")


# -----------------------------
# MAIN PROGRAM
# -----------------------------
def main():

    data = load_data()

    while True:

        print("\n")
        print("======================================")
        print("       🎓 STUDENT EXPENSE TRACKER")
        print("======================================")

        print("1. 💰 Set Monthly Budget")
        print("2. ➕ Add Expense")
        print("3. 📋 View Expenses")
        print("4. 💸 Show Balance")
        print("5. 📊 Category Summary")
        print("6. 🚪 Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            set_budget(data)

        elif choice == "2":
            add_expense(data)

        elif choice == "3":
            view_expenses(data)

        elif choice == "4":
            show_balance(data)

        elif choice == "5":
            category_summary(data)

        elif choice == "6":
            print("\n👋 Thanks for using Student Expense Tracker!")
            break

        else:
            print("\n❌ Invalid choice. Try again.")


main()