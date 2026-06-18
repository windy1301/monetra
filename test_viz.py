import matplotlib.pyplot as plt
from budget_planner_sqlite import BudgetPlannerSQLite

app = BudgetPlannerSQLite()

data = app.get_transactions()

print("TOTAL:", len(data))

if len(data) == 0:
    print("❌ No data")
    exit()

# =========================
# CASHFLOW (INCOME vs EXPENSE)
# =========================
income = 0
expense = 0

for row in data:
    trans_type = row["type"]
    amount = row["amount"]

    if trans_type == "income":
        income += amount
    elif trans_type == "expense":
        expense += amount

plt.figure()
plt.bar(["Income", "Expense"], [income, expense])
plt.title("Cashflow Overview")
plt.ylabel("Amount")
plt.tight_layout()
plt.show()

# =========================
# EXPENSE BY CATEGORY
# =========================
category_totals = {}

for row in data:
    if row["type"] == "expense":
        cat = row["category"]
        amt = row["amount"]

        if cat not in category_totals:
            category_totals[cat] = 0
        category_totals[cat] += amt

plt.figure()
plt.bar(category_totals.keys(), category_totals.values())
plt.title("Expenses by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.tight_layout()
plt.show()