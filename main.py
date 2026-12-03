import json
from expenses import (
    add_expense,
    view_expenses,
    update_expense,
    save_expenses,
    delete_expense,
    search_expense,
    expense_summary,
    load_expenses
)
expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expense")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Search Expense")
    print("6. Expense Summary")
    print("8. Save Expense")
    print("7. Exit")


    choice = int(input("Enter your choice:"))
    if choice == 1:
        amount = float(input("Enter your Amount:"))
        category = input("Enter Category:")
        description = input("Enter Description:")
        date = input("Enter Date:")
        add_expense(expenses, amount, category, description, date)
        print("Expense Added. And u need to save it by press 8.")
    elif choice == 8:
        save_expenses(expenses)
    elif choice ==2:
        view_expenses(expenses)
    elif choice == 3:
        expenses = load_expenses()
        expense_id = int(input("Enter your Expense ID:"))
        new_amount = float(input("Enter New Amount:"))
        new_category = input("Enter New Category:")
        new_description = input("Enter New Description:")
        new_date = input("Enter New Date:")
        result = update_expense(expenses, expense_id, new_amount, new_category, new_description, new_date)
        if result:
            save_expenses(expenses)
    elif choice == 4:
        expenses = load_expenses()
        expense_id = int(input("Enter Expense ID to Delete:"))
        result = delete_expense(expenses, expense_id)
        if result:
            save_expenses(expenses)
    elif choice == 5:
        expense_id = int(input("Enter Expense ID to search:"))
        print(search_expense(expenses, expense_id))
    elif choice == 6:
        count, amount, categories = expense_summary(expenses)
        print("\n=========EXPENSE SUMMARY==========")
        print("Total Expenses:", count)
        print("Total Amount", amount)
        print("\n====Category-Wise Summary:====")
        for category, total in categories.items():
            print(f"{category}:{total}")

    elif choice == 7:
        print("Thank You for using Expense Tracker!")
        break
    else:
        print("Invalid choice! Please try again.")