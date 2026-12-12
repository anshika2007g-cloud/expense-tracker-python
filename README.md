# 💰 Expense Tracker & Financial Analyzer

**A Python-based project to manage income and expenses, analyze spending habits, and generate financial reports.**

## 📌 About the Project

I created this project to make managing personal income and expenses easier. Instead of maintaining financial records manually, this application allows users to store their transactions, track their spending, and understand where their money is going.

While building this project, I worked with Python, SQLite, Pandas, and Matplotlib to understand how these technologies can be used together in a real-world application.

The project runs in the terminal and provides a simple menu through which users can manage and analyze their financial records.

## ✨ Features

- Add income and expense transactions.
- View all previously added transactions.
- Search transactions by category, keyword, or type.
- Update existing transaction details.
- Delete transactions when required.
- View monthly income and expense summaries.
- Analyze expenses based on categories.
- Generate bar charts and pie charts.
- Export financial reports in CSV and Excel formats.
- Store transaction records permanently using SQLite.
- Validate user input and handle common errors.
- Run unit tests to check important functionalities.

## 🛠️ Technologies I Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| OOP | Organizing the code using classes |
| SQLite3 | Storing transaction data |
| Pandas | Analyzing financial data |
| NumPy | Performing numerical calculations |
| Matplotlib | Creating charts and visualizations |
| openpyxl | Exporting reports to Excel |
| unittest | Testing project functionality |

## 🏗️ Project Structure

I divided the project into different files so that each part has its own responsibility.

```text
expense-tracker-python/
│
├── src/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── tracker.py
│   ├── analyzer.py
│   └── report_generator.py
│
├── data/
├── visuals/
├── reports/
├── tests/
│   └── test_tracker.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

### What each file does

- **main.py:** Displays the menu and takes input from the user.
- **models.py:** Defines the transaction structure and handles validation.
- **database.py:** Handles SQLite database operations.
- **tracker.py:** Manages adding, viewing, searching, updating, and deleting transactions.
- **analyzer.py:** Performs financial analysis using Pandas.
- **report_generator.py:** Creates charts and exports reports.
- **tests/:** Contains unit tests for checking the main functionality.

## 🗄️ Database Design

I used SQLite to store all income and expense transactions.

The database contains a table named `transactions` with the following columns:

| Column | Description |
|---|---|
| transaction_id | Unique ID for each transaction |
| date | Date of the transaction |
| transaction_type | Income or Expense |
| category | Transaction category |
| description | Additional details |
| amount | Transaction amount |

I used parameterized SQL queries to interact with the database safely.

## ⚙️ How the Project Works

1. The application starts by displaying a menu.
2. The user selects an option, such as adding income or recording an expense.
3. The application validates the entered details.
4. Transaction data is stored in the SQLite database.
5. Pandas is used to analyze the stored financial records.
6. Matplotlib generates charts to make spending patterns easier to understand.
7. Users can export their financial data into CSV or Excel reports.

## 💻 Installation & Setup

**Requirements:** Python 3.9 or above.

### 1. Clone the repository

```bash
git clone https://github.com/anshika2007g-cloud/expense-tracker-python.git
cd expense-tracker-python
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install the required libraries

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

Open the project folder and run:

```bash
python src/main.py
```

The application will display a menu like this:

```text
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

The database is created automatically when the application runs for the first time.

## 🧪 Run Tests

I have included unit tests to check important project operations.

Run the tests using:

```bash
python -m unittest tests.test_tracker -v
```

## 📊 Example Output

**Adding an Expense:**

```text
Enter your choice (1-11): 2

--- Add Expense ---
Date (YYYY-MM-DD): 2026-01-10
Category: Rent
Description: Monthly rent
Amount: 15000

Expense added successfully!
```

**Monthly Summary:**

```text
--- Monthly Summary ---

  month    total_income    total_expense    net_savings
  2026-01     50000.0         19400.0         30600.0
```

## 🎯 What I Learned

While working on this project, I got practical experience with:

- Python programming and object-oriented concepts.
- Connecting Python applications with SQLite databases.
- Performing data analysis using Pandas and NumPy.
- Creating data visualizations using Matplotlib.
- Working with CSV and Excel files.
- Organizing code into separate modules.
- Writing unit tests and handling errors.

This project helped me understand how Python can be used not only for programming but also for solving practical data management and analysis problems.

## 🚀 Future Improvements

I would like to improve this project further by adding:

- Monthly budget limits and spending alerts.
- User login and authentication.
- Automatic recurring transactions.
- A web-based dashboard using Streamlit or Flask.
- Support for multiple currencies.
- Data backup and restore functionality.

## 📄 License

This project is licensed under the MIT License.

---

**Created by [Anshika Gupta](https://github.com/anshika2007g-cloud)**
