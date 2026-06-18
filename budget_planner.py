# budget_planner.py

import json
from datetime import datetime
import os

class BudgetPlanner:
    def __init__(self, filename="transactions.json"):
        self.filename = filename
        self.transactions = []
        self.load_data()
    
    def add_transaction(self, trans_type, description, amount, category):
        """Add income or expense"""
        transaction = {
            "type": trans_type,  # "income" or "expense"
            "description": description,
            "amount": amount,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.transactions.append(transaction)
        self.save_data()
        print(f"✓ {trans_type} added: {description} - ${amount}")
    
    def get_balance(self):
        """Calculate current balance"""
        balance = 0
        for t in self.transactions:
            if t["type"] == "income":
                balance += t["amount"]
            else:
                balance -= t["amount"]
        return balance
    
    def view_transactions(self):
        """Display all transactions"""
        if not self.transactions:
            print("No transactions yet.")
            return
        
        print("\n" + "="*70)
        print(f"{'Date':<20} {'Type':<8} {'Category':<12} {'Description':<20} {'Amount':>8}")
        print("-"*70)
        for t in self.transactions:
            print(f"{t['date']:<20} {t['type']:<8} {t['category']:<12} "
                  f"{t['description']:<20} ${t['amount']:>7.2f}")
        print("="*70)
        print(f"Current Balance: ${self.get_balance():.2f}")
    
    def expenses_by_category(self):
        """Summarize expenses by category"""
        categories = {}
        for t in self.transactions:
            if t["type"] == "expense":
                categories[t["category"]] = categories.get(t["category"], 0) + t["amount"]
        
        if not categories:
            print("No expenses recorded.")
            return
        
        print("\nExpenses by Category:")
        print("-"*30)
        for cat, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            print(f"{cat:<15}: ${amount:>8.2f}")
    
    def save_data(self):
        """Save to JSON file"""
        with open(self.filename, 'w') as f:
            json.dump(self.transactions, f, indent=2)
    
    def load_data(self):
        """Load from JSON file"""
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                self.transactions = json.load(f)


def main():
    planner = BudgetPlanner()
    
    while True:
        print("\n" + "="*30)
        print("   PERSONAL BUDGET PLANNER")
        print("="*30)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. View All Transactions")
        print("5. View Expenses by Category")
        print("6. Exit")
        
        choice = input("\nChoose option (1-6): ").strip()
        
        if choice == "1":
            desc = input("Description: ")
            amount = float(input("Amount: $"))
            category = input("Category (e.g., Salary, Gift): ")
            planner.add_transaction("income", desc, amount, category)
        
        elif choice == "2":
            desc = input("Description: ")
            amount = float(input("Amount: $"))
            category = input("Category (e.g., Food, Rent, Transport): ")
            planner.add_transaction("expense", desc, amount, category)
        
        elif choice == "3":
            print(f"\n💰 Current Balance: ${planner.get_balance():.2f}")
        
        elif choice == "4":
            planner.view_transactions()
        
        elif choice == "5":
            planner.expenses_by_category()
        
        elif choice == "6":
            print("Goodbye! 💰")
            break
        
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    planner = BudgetPlanner()
