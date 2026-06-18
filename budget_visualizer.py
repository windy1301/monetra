import matplotlib.pyplot as plt
from datetime import datetime


class BudgetVisualizer:
    def __init__(self, planner):
        self.planner = planner

    # =========================
    # 1. Income vs Expense
    # =========================
    def plot_income_vs_expenses(self, months=6):
        data = self._get_monthly_summary(months)

        if not data:
            print("⚠️ No data available for chart")
            return

        months_list = [d["month"] for d in data]
        income = [d["income"] for d in data]
        expense = [d["expense"] for d in data]

        plt.figure()
        plt.plot(months_list, income, label="Income")
        plt.plot(months_list, expense, label="Expense")
        plt.title("Income vs Expenses")
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    # =========================
    # 2. Pie Chart
    # =========================
    def plot_expense_pie_chart(self, month_year=None):
        data = self.planner.get_expenses_by_category(month_year)

        if not data:
            print("⚠️ No expense data")
            return

        labels = [d["category"] for d in data]
        values = [d["total"] for d in data]

        plt.figure()
        plt.pie(values, labels=labels, autopct="%1.1f%%")
        plt.title("Expense Distribution")
        plt.show()

    # =========================
    # 3. Category Trend
    # =========================
    def plot_category_trend(self, categories, months=6):
        data = self._get_category_trend(categories, months)

        if not data:
            print("⚠️ No trend data")
            return

        plt.figure()

        for cat in categories:
            plt.plot(
                [d["month"] for d in data],
                [d["data"].get(cat, 0) for d in data],
                label=cat
            )

        plt.title("Category Spending Trend")
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    # =========================
    # HELPER 1
    # =========================
    def _get_monthly_summary(self, months=6):
        query = """
        SELECT
            strftime('%Y-%m', date) as month,
            SUM(CASE WHEN type='income' THEN amount ELSE 0 END) as income,
            SUM(CASE WHEN type='expense' THEN amount ELSE 0 END) as expense
        FROM transactions
        GROUP BY month
        ORDER BY month ASC
        LIMIT ?
        """

        with self.planner.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (months,))
            rows = cursor.fetchall()

        return [dict(r) for r in rows]

    # =========================
    # HELPER 2
    # =========================
    def _get_category_trend(self, categories, months):
        query = """
        SELECT
            strftime('%Y-%m', date) as month,
            category,
            SUM(amount) as total
        FROM transactions
        WHERE type='expense'
        GROUP BY month, category
        ORDER BY month ASC
        """

        with self.planner.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()

        trend = {}

        for r in rows:
            m = r["month"]
            c = r["category"]
            v = r["total"]

            if m not in trend:
                trend[m] = {}

            trend[m][c] = v

        result = [
            {"month": m, "data": trend[m]}
            for m in sorted(trend.keys())
        ]

        return result