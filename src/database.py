"""
database.py
------------
This is the ONLY file that talks directly to SQLite.
Keeping all SQL in one place means:
  - If we ever change databases, we only edit this file.
  - It's easy to find and fix every query in one spot.

All queries use '?' placeholders (parameterized queries) instead of
string formatting, which protects against SQL injection.
"""

import sqlite3
import os

DB_FOLDER = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
DB_PATH = os.path.join(DB_FOLDER, "expense_tracker.db")


class Database:
    def __init__(self, db_path=DB_PATH):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self._create_table()

    def _get_connection(self):
        """Create a fresh connection for each operation (safe & simple for a CLI app)."""
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        """Create the transactions table if it doesn't already exist."""
        query = """
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            date             TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            category         TEXT NOT NULL,
            description      TEXT,
            amount           REAL NOT NULL
        );
        """
        try:
            with self._get_connection() as conn:
                conn.execute(query)
        except sqlite3.Error as e:
            raise RuntimeError(f"Database setup failed: {e}")

    # ---------- CREATE ----------
    def insert_transaction(self, transaction_tuple):
        """Insert one transaction. Returns the new transaction_id."""
        query = """
            INSERT INTO transactions (date, transaction_type, category, description, amount)
            VALUES (?, ?, ?, ?, ?)
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.execute(query, transaction_tuple)
                return cursor.lastrowid
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to insert transaction: {e}")

    # ---------- READ ----------
    def fetch_all(self):
        """Return every transaction, most recent date first."""
        query = "SELECT * FROM transactions ORDER BY date DESC, transaction_id DESC"
        try:
            with self._get_connection() as conn:
                return conn.execute(query).fetchall()
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to fetch transactions: {e}")

    def fetch_by_id(self, transaction_id):
        """Return a single transaction by its ID, or None if not found."""
        query = "SELECT * FROM transactions WHERE transaction_id = ?"
        try:
            with self._get_connection() as conn:
                return conn.execute(query, (transaction_id,)).fetchone()
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to fetch transaction: {e}")

    def search_transactions(self, keyword=None, category=None, transaction_type=None):
        """
        Flexible search: matches on category, description keyword, and/or type.
        Only filters that are provided (not None) are applied.
        """
        query = "SELECT * FROM transactions WHERE 1=1"
        params = []

        if keyword:
            query += " AND (description LIKE ? OR category LIKE ?)"
            like_term = f"%{keyword}%"
            params.extend([like_term, like_term])

        if category:
            query += " AND category = ?"
            params.append(category)

        if transaction_type:
            query += " AND transaction_type = ?"
            params.append(transaction_type)

        query += " ORDER BY date DESC"

        try:
            with self._get_connection() as conn:
                return conn.execute(query, params).fetchall()
        except sqlite3.Error as e:
            raise RuntimeError(f"Search failed: {e}")

    # ---------- UPDATE ----------
    def update_transaction(self, transaction_id, transaction_tuple):
        """Update all fields of an existing transaction by ID."""
        query = """
            UPDATE transactions
            SET date = ?, transaction_type = ?, category = ?, description = ?, amount = ?
            WHERE transaction_id = ?
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.execute(query, transaction_tuple + (transaction_id,))
                return cursor.rowcount  # number of rows updated (0 or 1)
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to update transaction: {e}")

    # ---------- DELETE ----------
    def delete_transaction(self, transaction_id):
        """Delete a transaction by ID. Returns number of rows deleted (0 or 1)."""
        query = "DELETE FROM transactions WHERE transaction_id = ?"
        try:
            with self._get_connection() as conn:
                cursor = conn.execute(query, (transaction_id,))
                return cursor.rowcount
        except sqlite3.Error as e:
            raise RuntimeError(f"Failed to delete transaction: {e}")
