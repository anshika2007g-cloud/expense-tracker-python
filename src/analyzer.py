"""
analyzer.py
-----------
Defines the Analyzer class, which takes raw transaction data and uses
Pandas (and NumPy under the hood) to compute financial insights:
totals, monthly summaries, category breakdowns, and more.

This file does NOT touch the database directly - it receives a list
of Transaction objects and converts them into a DataFrame to work with.
"""

import pandas as pd
import numpy as np


class Analyzer:
    def __init__(self, transactions):
        """
        transactions: a list of Transaction objects (from tracker.py)
        """
        self.df = self._build_dataframe(transactions)

    @staticmethod
    def _build_dataframe(transactions):
        """Convert a list of Transaction objects into a clean Pandas DataFrame."""
        if not transactions:
            return pd.DataFrame(columns=["transaction_id", "date", "transaction_type",
                                          "category", "description", "amount"])

        records = [{
            "transaction_id": t.transaction_id,
            "date": t.date,
            "transaction_type": t.transaction_type,
            "category": t.category,
            "description": t.description,
            "amount": t.amount
        } for t in transactions]

        df = pd.DataFrame(records)
        df["date"] = pd.to_datetime(df["date"])
        df["month"] = df["date"].dt.to_period("M").astype(str)
        return df

    def has_data(self):
        return not self.df.empty

    # ---------- Core totals ----------
    def total_income(self):
        return round(self.df.loc[self.df.transaction_type == "Income", "amount"].sum(), 2)

    def total_expense(self):
        return round(self.df.loc[self.df.transaction_type == "Expense", "amount"].sum(), 2)

    def net_savings(self):
        return round(self.total_income() - self.total_expense(), 2)

    def average_expense(self):
        expenses = self.df.loc[self.df.transaction_type == "Expense", "amount"]
        return round(float(np.mean(expenses)), 2) if not expenses.empty else 0.0

    def highest_transaction(self):
        """Returns the single largest transaction (row) overall."""
        if self.df.empty:
            return None
        idx = self.df["amount"].idxmax()
        return self.df.loc[idx]

    def highest_expense_category(self):
        """Returns (category, total_amount) for the category with the most spending."""
        expenses = self.df[self.df.transaction_type == "Expense"]
        if expenses.empty:
            return None, 0.0
        grouped = expenses.groupby("category")["amount"].sum().sort_values(ascending=False)
        return grouped.index[0], round(grouped.iloc[0], 2)

    def number_of_transactions(self):
        return int(len(self.df))

    # ---------- Grouped summaries ----------
    def monthly_summary(self):
        """
        Returns a DataFrame: month | total_income | total_expense | net_savings
        """
        if self.df.empty:
            return pd.DataFrame(columns=["month", "total_income", "total_expense", "net_savings"])

        pivot = self.df.pivot_table(
            index="month",
            columns="transaction_type",
            values="amount",
            aggfunc="sum",
            fill_value=0
        ).reset_index()

        for col in ("Income", "Expense"):
            if col not in pivot.columns:
                pivot[col] = 0.0

        pivot["net_savings"] = pivot["Income"] - pivot["Expense"]
        pivot = pivot.rename(columns={"Income": "total_income", "Expense": "total_expense"})
        return pivot[["month", "total_income", "total_expense", "net_savings"]].sort_values("month")

    def category_wise_expense(self):
        """Returns a DataFrame: category | total_amount, sorted highest first."""
        expenses = self.df[self.df.transaction_type == "Expense"]
        if expenses.empty:
            return pd.DataFrame(columns=["category", "total_amount"])

        grouped = (expenses.groupby("category")["amount"]
                   .sum()
                   .reset_index()
                   .rename(columns={"amount": "total_amount"})
                   .sort_values("total_amount", ascending=False))
        return grouped

    def summary_report(self):
        """Returns a single dict with all key summary numbers (used by the menu + export)."""
        top_category, top_category_amount = self.highest_expense_category()
        highest_tx = self.highest_transaction()

        return {
            "Total Income": self.total_income(),
            "Total Expense": self.total_expense(),
            "Net Savings": self.net_savings(),
            "Average Expense": self.average_expense(),
            "Number of Transactions": self.number_of_transactions(),
            "Highest Expense Category": top_category if top_category else "N/A",
            "Highest Expense Category Amount": top_category_amount,
            "Highest Single Transaction": (
                f"{highest_tx['category']} - ₹{highest_tx['amount']:.2f} on "
                f"{highest_tx['date'].strftime('%Y-%m-%d')}"
            ) if highest_tx is not None else "N/A"
        }
