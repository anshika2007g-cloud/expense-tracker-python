# 💰 Expense Tracker & Financial Analyzer

A menu-driven Python application to track income and expenses, store them in a SQLite database, analyze spending patterns with Pandas, and generate charts and exportable reports — built as a portfolio project for a Data Analyst role.

---

## 📌 Project Overview

Managing personal finances often means scattered notes or spreadsheets. This project solves that with a single terminal application that:

- Records income and expense transactions in a persistent SQLite database
- Lets you search, update, and delete past entries
- Analyzes your data with Pandas (monthly trends, category breakdowns, savings)
- Visualizes spending with Matplotlib charts
- Exports clean reports to CSV or a multi-sheet Excel workbook

It's designed with a **layered architecture** (data model → database → business logic → analysis → reporting) that mirrors how real-world data applications are structured.

---

## ✨ Features

- ✅ Add Income / Add Expense
- ✅ View all transactions
- ✅ Search transactions (by keyword, category, or type)
- ✅ Update existing transactions
- ✅ Delete transactions
- ✅ Monthly income vs. expense summary
- ✅ Category-wise expense analysis
- ✅ Auto-generated charts (bar, pie) saved as image files
- ✅ Export full report to CSV or multi-sheet Excel
- ✅ Input validation and error handling throughout
- ✅ Unit-tested core logic

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core language |
| OOP (Classes) | Clean, modular code structure |
| SQLite3 | Persistent local database |
| Pandas | Data analysis & aggregation |
| NumPy | Numerical calculations (averages, etc.) |
| Matplotlib | Chart generation |
| openpyxl | Excel export engine |
| unittest | Automated testing |

---

## 🏗️ Project Architecture

```
expense-tracker-python/
│
├── src/
│   ├── main.py               # Menu-driven CLI - entry point
│   ├── models.py             # Transaction class (data + validation)
│   ├── database.py           # SQLite connection & queries
│   ├── tracker.py            # ExpenseTracker - business logic
│   ├── analyzer.py           # Analyzer - Pandas-based analysis
│   └── report_generator.py   # Charts (Matplotlib) + CSV/Excel export
│
├── data/                     # SQLite database file lives here (auto-created)
├── visuals/                  # Generated chart images (.png)
├── reports/                  # Exported CSV/Excel reports
├── tests/
│   └── test_tracker.py       # Unit tests
│
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

**Why this structure?** Each file has one job:
- `main.py` never touches SQL directly — it only calls `tracker.py`.
- `database.py` is the *only* file with SQL queries — easy to audit and change.
- `analyzer.py` and `report_generator.py` never touch the database — they only work with data already fetched, which keeps analysis logic reusable and testable.

---

## 🗄️ Database Design

Single table, `transactions`:

| Column | Type | Notes |
|---|---|---|
| transaction_id | INTEGER (PK, autoincrement) | Unique ID |
| date | TEXT | Stored as `YYYY-MM-DD` |
| transaction_type | TEXT | `'Income'` or `'Expense'` |
| category | TEXT | e.g. Food, Rent, Salary |
| description | TEXT | Optional note |
| amount | REAL | Always stored as a positive number |

All queries use **parameterized SQL** (`?` placeholders) to prevent SQL injection.

---

## ⚙️ How the Application Works

1. `main.py` displays a numbered menu and reads the user's choice.
2. Based on the choice, it calls a method on `ExpenseTracker` (e.g. `add_transaction`, `search_transactions`).
3. `ExpenseTracker` validates input via the `Transaction` class, then reads/writes through `Database`.
4. For analysis (Monthly Summary, Category Analysis, Charts, Export), transactions are fetched and passed into `Analyzer`, which builds a Pandas DataFrame and computes the requested statistics.
5. `ReportGenerator` takes the `Analyzer` output and either draws Matplotlib charts (saved to `visuals/`) or exports data to `reports/`.

---

## 💻 Installation

**Prerequisites:** Python 3.9+ installed.

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/expense-tracker-python.git
cd expense-tracker-python

# 2. (Recommended) Create a virtual environment
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## ▶️ How to Run

```bash
cd src
python main.py
```

You'll see a menu like this:

```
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
```

The SQLite database file is created automatically at `data/expense_tracker.db` on first run — no manual setup needed.

---

## 🧪 Running Tests

From the project root:

```bash
python -m unittest tests.test_tracker -v
```

All core logic (validation, add/search/update/delete, and analysis calculations) is covered by 18 unit tests.

---

## 📊 Example Usage

```
Enter your choice (1-11): 2

--- Add Expense ---
Date (YYYY-MM-DD): 2026-01-10
Category: Rent
Description (optional): Monthly rent
Amount: 15000
✔ Expense added successfully with ID 3.
```

```
Enter your choice (1-11): 7

--- Monthly Summary ---
  month  total_income  total_expense  net_savings
2026-01       50000.0        19400.0      30600.0
```

---

## 🖼️ Screenshots

> _Add screenshots here after running the app locally, e.g.:_

- `docs/screenshot_menu.png` — Main menu
- `docs/screenshot_summary.png` — Monthly summary output
- `visuals/monthly_income_vs_expense.png` — Generated bar chart
- `visuals/expense_distribution_pie.png` — Generated pie chart

---

## 🚀 Future Improvements

- Add a budget-limit feature with alerts when a category exceeds a set threshold
- Multi-user support with login/authentication
- Recurring transactions (e.g. auto-log monthly rent)
- Web dashboard version using Streamlit or Flask
- Currency support beyond ₹ (INR)
- Data backup/restore feature

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
