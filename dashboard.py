import matplotlib.pyplot as plt
from budget_planner_sqlite import BudgetPlannerSQLite


class Dashboard:
    def __init__(self):
        self.app = BudgetPlannerSQLite()
        self.data = self.app.get_transactions()

        print("TOTAL TRANSACTIONS:", len(self.data))

        if len(self.data) == 0:
            print("❌ No data found. Run seed_data.py first.")
            exit()

    def build(self):
        income = 0
        expense = 0
        category = {}

        for r in self.data:
            if r["type"] == "income":
                income += r["amount"]
            else:
                expense += r["amount"]
                cat = r["category"]
                category[cat] = category.get(cat, 0) + r["amount"]

        # =========================
        # CREATE GRID DASHBOARD
        # =========================
        fig, ax = plt.subplots(2, 2, figsize=(10, 8))

        # -------------------------
        # 1. CASHFLOW
        # -------------------------
        ax[0, 0].bar(["Income", "Expense"], [income, expense])
        ax[0, 0].set_title("💰 Cashflow")

        # -------------------------
        # 2. CATEGORY BAR
        # -------------------------
        ax[0, 1].bar(category.keys(), category.values())
        ax[0, 1].set_title("📦 Expenses by Category")
        ax[0, 1].tick_params(axis='x', rotation=30)

        # -------------------------
        # 3. PIE CHART
        # -------------------------
        ax[1, 0].pie(category.values(), labels=category.keys(), autopct="%1.1f%%")
        ax[1, 0].set_title("🥧 Distribution")

        # -------------------------
        # 4. SIMPLE TREND
        # -------------------------
        expenses = [r["amount"] for r in self.data if r["type"] == "expense"]
        ax[1, 1].plot(expenses, marker="o")
        ax[1, 1].set_title("📉 Expense Trend")

        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    Dashboard().build()