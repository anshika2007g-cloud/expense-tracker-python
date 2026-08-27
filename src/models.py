"""
models.py
---------
Defines the Transaction class - a simple "blueprint" for what a single
income or expense entry looks like in our application.

This class does NOT talk to the database and does NOT do any analysis.
Its only job is to represent one transaction's data in a structured way,
and to validate that the data going into it makes sense.
"""

from datetime import datetime


class Transaction:
    """
    Represents a single financial transaction (either Income or Expense).

    Attributes:
        transaction_id (int or None): Unique ID (assigned by the database).
                                       None if the transaction hasn't been saved yet.
        date (str): Date in 'YYYY-MM-DD' format.
        transaction_type (str): Either 'Income' or 'Expense'.
        category (str): e.g. 'Food', 'Salary', 'Rent', 'Entertainment'.
        description (str): Optional short note about the transaction.
        amount (float): Always a positive number.
    """

    VALID_TYPES = ("Income", "Expense")

    def __init__(self, date, transaction_type, category, description, amount, transaction_id=None):
        self.transaction_id = transaction_id
        self.date = self._validate_date(date)
        self.transaction_type = self._validate_type(transaction_type)
        self.category = self._validate_text(category, "Category")
        self.description = description if description else ""
        self.amount = self._validate_amount(amount)

    # ---------- Validation helpers ----------
    # Keeping validation INSIDE the model means bad data can never even
    # be constructed into a Transaction object in the first place.

    @staticmethod
    def _validate_date(date_str):
        """Check that the date is a real date in YYYY-MM-DD format."""
        try:
            parsed = datetime.strptime(date_str.strip(), "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")
        except (ValueError, AttributeError):
            raise ValueError(f"Invalid date: '{date_str}'. Expected format YYYY-MM-DD.")

    @staticmethod
    def _validate_type(t_type):
        """Ensure transaction type is either 'Income' or 'Expense'."""
        t_type = t_type.strip().capitalize() if isinstance(t_type, str) else ""
        if t_type not in Transaction.VALID_TYPES:
            raise ValueError(f"Invalid transaction type: '{t_type}'. Must be 'Income' or 'Expense'.")
        return t_type

    @staticmethod
    def _validate_text(value, field_name):
        """Ensure a required text field is not empty."""
        if not value or not str(value).strip():
            raise ValueError(f"{field_name} cannot be empty.")
        return str(value).strip().title()

    @staticmethod
    def _validate_amount(amount):
        """Ensure amount is a positive number."""
        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid amount: '{amount}'. Must be a number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        return round(amount, 2)

    # ---------- Convenience methods ----------

    def to_tuple(self):
        """
        Convert transaction into a tuple, ready for insertion into SQLite.
        Order matches the database column order (excluding transaction_id,
        since SQLite auto-generates it).
        """
        return (self.date, self.transaction_type, self.category, self.description, self.amount)

    def __str__(self):
        """Human-readable representation, used when printing transactions in the menu."""
        id_display = self.transaction_id if self.transaction_id is not None else "—"
        return (f"[{id_display}] {self.date} | {self.transaction_type:8} | "
                f"{self.category:15} | ₹{self.amount:>10.2f} | {self.description}")
