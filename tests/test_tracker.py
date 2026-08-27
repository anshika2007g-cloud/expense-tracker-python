"""
test_tracker.py
----------------
Basic unit tests for the core logic of the Expense Tracker project.

Run with:  python -m pytest tests/test_tracker.py
        or: python -m unittest tests/test_tracker.py

These tests use a temporary, throwaway SQLite database so they never
touch your real data in data/expense_tracker.db.
"""

import os
import sys
import unittest

# Make sure src/ is importable when running tests from the project root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from models import Transaction
from database import Database
from tracker import ExpenseTracker
from analyzer import Analyzer


TEST_DB_PATH = os.path.join(os.path.dirname(__file__), "test_temp.db")


class TestTransactionModel(unittest.TestCase):
    """Tests for models.py - validation logic."""

    def test_valid_transaction_creates_successfully(self):
        t = Transaction("2026-01-01", "Expense", "Food", "Lunch", 200)
        self.assertEqual(t.date, "2026-01-01")
        self.assertEqual(t.transaction_type, "Expense")
        self.assertEqual(t.amount, 200.0)

    def test_invalid_date_raises_error(self):
        with self.assertRaises(ValueError):
            Transaction("2026-13-40", "Expense", "Food", "Lunch", 200)

    def test_invalid_type_raises_error(self):
        with self.assertRaises(ValueError):
            Transaction("2026-01-01", "Gift", "Food", "Lunch", 200)

    def test_empty_category_raises_error(self):
        with self.assertRaises(ValueError):
            Transaction("2026-01-01", "Expense", "", "Lunch", 200)

    def test_negative_amount_raises_error(self):
        with self.assertRaises(ValueError):
            Transaction("2026-01-01", "Expense", "Food", "Lunch", -50)

    def test_non_numeric_amount_raises_error(self):
        with self.assertRaises(ValueError):
            Transaction("2026-01-01", "Expense", "Food", "Lunch", "abc")


class TestExpenseTracker(unittest.TestCase):
    """Tests for tracker.py - business logic backed by a real temp SQLite DB."""

    def setUp(self):
        """Runs before every test - gives each test a fresh, empty database."""
        if os.path.exists(TEST_DB_PATH):
            os.remove(TEST_DB_PATH)
        self.db = Database(TEST_DB_PATH)
        self.tracker = ExpenseTracker(self.db)

    def tearDown(self):
        """Runs after every test - cleans up the temp database file."""
        if os.path.exists(TEST_DB_PATH):
            os.remove(TEST_DB_PATH)

    def test_add_transaction_returns_id(self):
        new_id = self.tracker.add_transaction("2026-01-01", "Income", "Salary", "Jan salary", 50000)
        self.assertIsInstance(new_id, int)
        self.assertGreater(new_id, 0)

    def test_get_all_transactions_returns_added_items(self):
        self.tracker.add_transaction("2026-01-01", "Income", "Salary", "Jan salary", 50000)
        self.tracker.add_transaction("2026-01-05", "Expense", "Food", "Groceries", 2000)
        transactions = self.tracker.get_all_transactions()
        self.assertEqual(len(transactions), 2)

    def test_search_by_keyword(self):
        self.tracker.add_transaction("2026-01-05", "Expense", "Food", "Groceries", 2000)
        self.tracker.add_transaction("2026-01-06", "Expense", "Rent", "Monthly rent", 15000)
        results = self.tracker.search_transactions(keyword="groceries")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].category, "Food")

    def test_update_transaction_changes_data(self):
        new_id = self.tracker.add_transaction("2026-01-05", "Expense", "Food", "Groceries", 2000)
        success = self.tracker.update_transaction(new_id, "2026-01-05", "Expense", "Food", "Groceries updated", 2500)
        self.assertTrue(success)
        updated = self.tracker.get_all_transactions()[0]
        self.assertEqual(updated.amount, 2500.0)
        self.assertEqual(updated.description, "Groceries updated")

    def test_update_nonexistent_transaction_returns_false(self):
        success = self.tracker.update_transaction(9999, "2026-01-05", "Expense", "Food", "X", 100)
        self.assertFalse(success)

    def test_delete_transaction_removes_it(self):
        new_id = self.tracker.add_transaction("2026-01-05", "Expense", "Food", "Groceries", 2000)
        success = self.tracker.delete_transaction(new_id)
        self.assertTrue(success)
        self.assertEqual(len(self.tracker.get_all_transactions()), 0)

    def test_delete_nonexistent_transaction_returns_false(self):
        success = self.tracker.delete_transaction(9999)
        self.assertFalse(success)


class TestAnalyzer(unittest.TestCase):
    """Tests for analyzer.py - Pandas-based calculations."""

    def setUp(self):
        if os.path.exists(TEST_DB_PATH):
            os.remove(TEST_DB_PATH)
        self.db = Database(TEST_DB_PATH)
        self.tracker = ExpenseTracker(self.db)
        self.tracker.add_transaction("2026-01-01", "Income", "Salary", "Jan salary", 50000)
        self.tracker.add_transaction("2026-01-05", "Expense", "Food", "Groceries", 3000)
        self.tracker.add_transaction("2026-01-10", "Expense", "Rent", "Jan rent", 15000)
        self.analyzer = Analyzer(self.tracker.get_all_transactions())

    def tearDown(self):
        if os.path.exists(TEST_DB_PATH):
            os.remove(TEST_DB_PATH)

    def test_total_income(self):
        self.assertEqual(self.analyzer.total_income(), 50000.0)

    def test_total_expense(self):
        self.assertEqual(self.analyzer.total_expense(), 18000.0)

    def test_net_savings(self):
        self.assertEqual(self.analyzer.net_savings(), 32000.0)

    def test_highest_expense_category(self):
        category, amount = self.analyzer.highest_expense_category()
        self.assertEqual(category, "Rent")
        self.assertEqual(amount, 15000.0)

    def test_number_of_transactions(self):
        self.assertEqual(self.analyzer.number_of_transactions(), 3)


if __name__ == "__main__":
    unittest.main()
