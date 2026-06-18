import os
import sqlite3
from datetime import datetime


class BudgetPlannerSQLite:
    def __init__(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))

        self.db_path = os.path.join(BASE_DIR, "db", "budget.db")
        self.schema_path = os.path.join(BASE_DIR, "db", "schema.sql")

        # 👇 TARUH DI SINI
        print("EXISTS DB:", os.path.exists(self.db_path))
        print("EXISTS SCHEMA:", os.path.exists(self.schema_path))

        print("📦 DB:", self.db_path)
        print("📄 SCHEMA:", self.schema_path)

        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

        self.init_database()

    # =========================
    # INIT DB
    # =========================
    def init_database(self):
        with open(self.schema_path, "r", encoding="utf-8") as f:
            schema = f.read()

        self.conn.executescript(schema)
        self.conn.commit()

    # =========================
    # CONNECTION
    # =========================
    def get_connection(self):
        return self.conn

    # =========================
    # ADD
    # =========================
    def add_transaction(self, trans_type, description, amount, category, date=None):
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.conn.execute("""
            INSERT INTO transactions
            (type, description, amount, category, date)
            VALUES (?, ?, ?, ?, ?)
        """, (trans_type, description, amount, category, date))

        self.conn.commit()

    # =========================
    # READ
    # =========================
    def get_transactions(self, limit=200):
        return self.conn.execute("""
            SELECT * FROM transactions
            ORDER BY date DESC
            LIMIT ?
        """, (limit,)).fetchall()

    # =========================
    # SUMMARY
    # =========================
    def get_summary(self):
        row = self.conn.execute("""
            SELECT
                SUM(CASE WHEN type='income' THEN amount ELSE 0 END) income,
                SUM(CASE WHEN type='expense' THEN amount ELSE 0 END) expense
            FROM transactions
        """).fetchone()

        income = row["income"] or 0
        expense = row["expense"] or 0

        return income, expense, income - expense