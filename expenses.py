import json
def add_expense(expenses, amount, category, description, date):
    expense = {
        "id": len(expenses) + 1,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }
    expenses.append(expense)

    return expense

def save_expenses(expenses):
    with open("expenses.json", "w")as file:
        json.dump(expenses, file, indent=4)

def load_expenses():

    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
        return expenses
    except FileNotFoundError:
        return[]    

def view_expenses(expenses):
    if not expenses:
        print("No expenses found!")
        return

    for expense in expenses:
        print(
            f"ID: {expense["id"]} | "
            f"Amount: Rs.{expense["amount"]} | "
            f"Category: {expense["category"]}| "
            f"Description: {expense["description"]} | "
            f"Date: {expense["date"]}"
        )
def delete_expense(expenses, expense_id):
    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            return expense

    return None

def update_expense(expenses, expense_id, new_amount, new_category, new_description, new_date):
    for expense in expenses:
        if expense["id"] == expense_id:
            expense["amount"] = new_amount
            expense["category"] = new_category
            expense["description"] = new_description
            expense["date"] = new_date

        return expense
    return None


def search_expense(expenses, expense_id):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    return None

def expense_summary(expenses):
    if not expenses:
        print("No expense exist.")
        return 0, 0, {}
    total_expenses = len(expenses)
    total_amount = 0
    category_totals = {}
    for expense in expenses:
        total_amount += expense["amount"]
        category = expense["category"]
        if category not in category_totals:
            category_totals[category] =  0
        category_totals[category] += expense["amount"]
    return total_expenses, total_amount, category_totals
     
