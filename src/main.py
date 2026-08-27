"""
main.py
-------
Entry point for the Expense Tracker & Financial Analyzer.

This file is the "front desk": it shows the menu, reads user input,
and calls the appropriate methods on ExpenseTracker / Analyzer /
ReportGenerator. It contains NO business logic and NO database code
of its own - that separation is the whole point of this architecture.
"""

from tracker import ExpenseTracker
from analyzer import Analyzer
from report_generator import ReportGenerator


MENU_TEXT = """
==================================================
   EXPENSE TRACKER & FINANCIAL ANALYZER
==================================================
 1. Add Income
 2. Add Expense
 3. View Transactions
 4. Search Transactions
 5. Update Transaction
 6. Delete Transaction
 7. Monthly Summary
 8. Category-wise Analysis
 9. Generate Charts
10. Export Report (CSV/Excel)
11. Exit
==================================================
"""


def get_non_empty_input(prompt):
    """Keep asking until the user provides a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def add_transaction_flow(tracker, transaction_type):
    """Shared flow for both 'Add Income' and 'Add Expense' menu options."""
    print(f"\n--- Add {transaction_type} ---")
    date = get_non_empty_input("Date (YYYY-MM-DD): ")
    category = get_non_empty_input("Category: ")
    description = input("Description (optional): ").strip()
    amount = get_non_empty_input("Amount: ")

    try:
        new_id = tracker.add_transaction(date, transaction_type, category, description, amount)
        print(f"✔ {transaction_type} added successfully with ID {new_id}.")
    except ValueError as e:
        print(f"✘ Could not add transaction: {e}")
    except RuntimeError as e:
        print(f"✘ Database error: {e}")


def view_transactions(tracker):
    print("\n--- All Transactions ---")
    transactions = tracker.get_all_transactions()
    if not transactions:
        print("No transactions found yet.")
        return
    for t in transactions:
        print(t)
    print(f"\nTotal: {len(transactions)} transaction(s).")


def search_transactions_flow(tracker):
    print("\n--- Search Transactions ---")
    print("Leave a field blank to skip that filter.")
    keyword = input("Keyword (matches description/category): ").strip() or None
    category = input("Exact category: ").strip() or None
    t_type = input("Type (Income/Expense): ").strip().capitalize() or None

    try:
        results = tracker.search_transactions(keyword=keyword, category=category, transaction_type=t_type)
        if not results:
            print("No matching transactions found.")
        else:
            for t in results:
                print(t)
            print(f"\nFound {len(results)} matching transaction(s).")
    except RuntimeError as e:
        print(f"✘ Search failed: {e}")


def update_transaction_flow(tracker):
    print("\n--- Update Transaction ---")
    try:
        transaction_id = int(get_non_empty_input("Enter Transaction ID to update: "))
    except ValueError:
        print("✘ Transaction ID must be a number.")
        return

    print("Enter new values (this replaces all fields for that transaction):")
    date = get_non_empty_input("Date (YYYY-MM-DD): ")
    t_type = get_non_empty_input("Type (Income/Expense): ")
    category = get_non_empty_input("Category: ")
    description = input("Description (optional): ").strip()
    amount = get_non_empty_input("Amount: ")

    try:
        success = tracker.update_transaction(transaction_id, date, t_type, category, description, amount)
        if success:
            print(f"✔ Transaction {transaction_id} updated successfully.")
        else:
            print(f"✘ No transaction found with ID {transaction_id}.")
    except ValueError as e:
        print(f"✘ Could not update transaction: {e}")
    except RuntimeError as e:
        print(f"✘ Database error: {e}")


def delete_transaction_flow(tracker):
    print("\n--- Delete Transaction ---")
    try:
        transaction_id = int(get_non_empty_input("Enter Transaction ID to delete: "))
    except ValueError:
        print("✘ Transaction ID must be a number.")
        return

    confirm = input(f"Are you sure you want to delete transaction {transaction_id}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled.")
        return

    try:
        success = tracker.delete_transaction(transaction_id)
        if success:
            print(f"✔ Transaction {transaction_id} deleted.")
        else:
            print(f"✘ No transaction found with ID {transaction_id}.")
    except RuntimeError as e:
        print(f"✘ Database error: {e}")


def monthly_summary_flow(tracker):
    print("\n--- Monthly Summary ---")
    analyzer = Analyzer(tracker.get_all_transactions())
    if not analyzer.has_data():
        print("No transactions available yet.")
        return

    summary = analyzer.monthly_summary()
    print(summary.to_string(index=False))


def category_analysis_flow(tracker):
    print("\n--- Category-wise Analysis ---")
    analyzer = Analyzer(tracker.get_all_transactions())
    if not analyzer.has_data():
        print("No transactions available yet.")
        return

    print(analyzer.category_wise_expense().to_string(index=False))
    print("\n--- Overall Summary ---")
    for key, value in analyzer.summary_report().items():
        print(f"{key}: {value}")


def generate_charts_flow(tracker):
    print("\n--- Generate Charts ---")
    analyzer = Analyzer(tracker.get_all_transactions())
    if not analyzer.has_data():
        print("No transactions available yet. Add some data first.")
        return

    report_gen = ReportGenerator(analyzer)
    paths = report_gen.generate_all_charts()
    if not paths:
        print("Could not generate charts (not enough data).")
        return

    print("✔ Charts generated:")
    for p in paths:
        print(f"   - {p}")


def export_report_flow(tracker):
    print("\n--- Export Report ---")
    analyzer = Analyzer(tracker.get_all_transactions())
    if not analyzer.has_data():
        print("No transactions available yet. Add some data first.")
        return

    report_gen = ReportGenerator(analyzer)
    choice = input("Export as (1) CSV or (2) Excel? Enter 1 or 2: ").strip()

    try:
        if choice == "1":
            path = report_gen.export_transactions_csv()
            print(f"✔ CSV exported to: {path}")
        elif choice == "2":
            path = report_gen.export_transactions_excel()
            print(f"✔ Excel report exported to: {path}")
        else:
            print("✘ Invalid choice. Please enter 1 or 2.")
    except Exception as e:
        print(f"✘ Export failed: {e}")


def main():
    tracker = ExpenseTracker()
    print("Welcome to the Expense Tracker & Financial Analyzer!")

    while True:
        print(MENU_TEXT)
        choice = input("Enter your choice (1-11): ").strip()

        if choice == "1":
            add_transaction_flow(tracker, "Income")
        elif choice == "2":
            add_transaction_flow(tracker, "Expense")
        elif choice == "3":
            view_transactions(tracker)
        elif choice == "4":
            search_transactions_flow(tracker)
        elif choice == "5":
            update_transaction_flow(tracker)
        elif choice == "6":
            delete_transaction_flow(tracker)
        elif choice == "7":
            monthly_summary_flow(tracker)
        elif choice == "8":
            category_analysis_flow(tracker)
        elif choice == "9":
            generate_charts_flow(tracker)
        elif choice == "10":
            export_report_flow(tracker)
        elif choice == "11":
            print("Thank you for using the Expense Tracker. Goodbye!")
            break
        else:
            print("✘ Invalid choice. Please enter a number between 1 and 11.")


if __name__ == "__main__":
    main()
