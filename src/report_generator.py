"""
report_generator.py
--------------------
Defines the ReportGenerator class, responsible for:
  1. Creating and saving Matplotlib charts to the visuals/ folder.
  2. Exporting transaction data and analysis summaries to CSV/Excel
     in the reports/ folder.

This file takes an Analyzer object (from analyzer.py) as input, so it
never needs to touch the database or do its own calculations.
"""

import os
import matplotlib
matplotlib.use("Agg")  # Use non-interactive backend so charts save without needing a display
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
VISUALS_DIR = os.path.join(BASE_DIR, "visuals")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")


class ReportGenerator:
    def __init__(self, analyzer):
        self.analyzer = analyzer
        os.makedirs(VISUALS_DIR, exist_ok=True)
        os.makedirs(REPORTS_DIR, exist_ok=True)

    # ---------- Charts ----------
    def plot_monthly_income_vs_expense(self, filename="monthly_income_vs_expense.png"):
        """Bar chart comparing income vs expense for each month."""
        data = self.analyzer.monthly_summary()
        if data.empty:
            return None

        fig, ax = plt.subplots(figsize=(8, 5))
        x = range(len(data))
        width = 0.35

        ax.bar([i - width / 2 for i in x], data["total_income"], width, label="Income", color="#2E8B57")
        ax.bar([i + width / 2 for i in x], data["total_expense"], width, label="Expense", color="#C0392B")

        ax.set_xlabel("Month")
        ax.set_ylabel("Amount (₹)")
        ax.set_title("Monthly Income vs Expense")
        ax.set_xticks(list(x))
        ax.set_xticklabels(data["month"], rotation=45)
        ax.legend()
        fig.tight_layout()

        path = os.path.join(VISUALS_DIR, filename)
        fig.savefig(path)
        plt.close(fig)
        return path

    def plot_category_wise_expense(self, filename="category_wise_expense.png"):
        """Bar chart of total expense per category."""
        data = self.analyzer.category_wise_expense()
        if data.empty:
            return None

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.bar(data["category"], data["total_amount"], color="#3498DB")
        ax.set_xlabel("Category")
        ax.set_ylabel("Total Expense (₹)")
        ax.set_title("Category-wise Expense")
        plt.xticks(rotation=45, ha="right")
        fig.tight_layout()

        path = os.path.join(VISUALS_DIR, filename)
        fig.savefig(path)
        plt.close(fig)
        return path

    def plot_expense_distribution_pie(self, filename="expense_distribution_pie.png"):
        """Pie chart showing what percentage of expenses each category takes up."""
        data = self.analyzer.category_wise_expense()
        if data.empty:
            return None

        fig, ax = plt.subplots(figsize=(7, 7))
        ax.pie(data["total_amount"], labels=data["category"], autopct="%1.1f%%", startangle=90)
        ax.set_title("Expense Distribution by Category")
        ax.axis("equal")
        fig.tight_layout()

        path = os.path.join(VISUALS_DIR, filename)
        fig.savefig(path)
        plt.close(fig)
        return path

    def generate_all_charts(self):
        """Generate all three charts in one call. Returns list of file paths created."""
        paths = [
            self.plot_monthly_income_vs_expense(),
            self.plot_category_wise_expense(),
            self.plot_expense_distribution_pie()
        ]
        return [p for p in paths if p is not None]

    # ---------- Export ----------
    def export_transactions_csv(self, filename="transactions.csv"):
        path = os.path.join(REPORTS_DIR, filename)
        self.analyzer.df.drop(columns=["month"], errors="ignore").to_csv(path, index=False)
        return path

    def export_transactions_excel(self, filename="transactions.xlsx"):
        path = os.path.join(REPORTS_DIR, filename)
        df_export = self.analyzer.df.drop(columns=["month"], errors="ignore")

        with pd.ExcelWriter(path, engine="openpyxl") as writer:
            df_export.to_excel(writer, sheet_name="Transactions", index=False)
            self.analyzer.monthly_summary().to_excel(writer, sheet_name="Monthly Summary", index=False)
            self.analyzer.category_wise_expense().to_excel(writer, sheet_name="Category Summary", index=False)

            summary_df = pd.DataFrame(
                list(self.analyzer.summary_report().items()),
                columns=["Metric", "Value"]
            )
            summary_df.to_excel(writer, sheet_name="Overall Summary", index=False)

        return path
