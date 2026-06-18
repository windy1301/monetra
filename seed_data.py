import os
from budget_planner_sqlite import BudgetPlannerSQLite

app = BudgetPlannerSQLite()

print("SEED DB PATH:", app.db_path)
print("ABS PATH:", os.path.abspath(app.db_path))

app.add_transaction("income", "Salary", 5000, "Job")
app.add_transaction("expense", "Food", 200, "Food")
app.add_transaction("expense", "Transport", 100, "Transport")
app.add_transaction("expense", "Coffee", 50, "Lifestyle")
app.add_transaction("income", "Freelance", 800, "Side Hustle")

print("\n=== TRANSACTIONS ===")
for t in app.get_transactions():
    print(dict(t))

print("✅ Seed selesai")