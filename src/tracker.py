"""
tracker.py
----------
Defines the ExpenseTracker class - the "manager" of the application.

This is where business logic lives: it uses Transaction (from models.py)
to validate data, and Database (from database.py) to persist it.

main.py should NEVER talk to the database directly - it always goes
through ExpenseTracker.
"""

from models import Transaction
from database import Database


class ExpenseTracker:
    def __init__(self, db=None):
        self.db = db if db else Database()

    # ---------- Add ----------
    def add_transaction(self, date, transaction_type, category, description, amount):
        """
        Validate and add a new transaction.
        Returns the new transaction's ID on success.
        Raises ValueError if the input data is invalid.
        """
        transaction = Transaction(date, transaction_type, category, description, amount)
        new_id = self.db.insert_transaction(transaction.to_tuple())
        return new_id

    # ---------- View ----------
    def get_all_transactions(self):
        """Return all transactions as a list of Transaction objects."""
        rows = self.db.fetch_all()
        return [self._row_to_transaction(row) for row in rows]

    # ---------- Search ----------
    def search_transactions(self, keyword=None, category=None, transaction_type=None):
        """Search transactions by keyword, category, and/or type."""
        rows = self.db.search_transactions(keyword, category, transaction_type)
        return [self._row_to_transaction(row) for row in rows]

    # ---------- Update ----------
    def update_transaction(self, transaction_id, date, transaction_type, category, description, amount):
        """
        Validate new data and update an existing transaction.
        Returns True if a row was updated, False if the ID didn't exist.
        """
        existing = self.db.fetch_by_id(transaction_id)
        if existing is None:
            return False

        transaction = Transaction(date, transaction_type, category, description, amount)
        rows_updated = self.db.update_transaction(transaction_id, transaction.to_tuple())
        return rows_updated > 0

    # ---------- Delete ----------
    def delete_transaction(self, transaction_id):
        """Delete a transaction by ID. Returns True if deleted, False if not found."""
        existing = self.db.fetch_by_id(transaction_id)
        if existing is None:
            return False
        rows_deleted = self.db.delete_transaction(transaction_id)
        return rows_deleted > 0

    # ---------- Helper ----------
    @staticmethod
    def _row_to_transaction(row):
        """
        Convert a raw SQLite row (tuple) back into a Transaction object.
        Row order: transaction_id, date, transaction_type, category, description, amount
        """
        transaction_id, date, transaction_type, category, description, amount = row
        return Transaction(date, transaction_type, category, description, amount, transaction_id)
