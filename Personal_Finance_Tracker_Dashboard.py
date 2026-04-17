import pandas as pd

# ----------------------------
# 1. Sample Expense Data
# ----------------------------
data = pd.DataFrame({
    "date": ["2026-04-01", "2026-04-02", "2026-04-03", "2026-04-04", "2026-04-05"],
    "category": ["Food", "Travel", "Shopping", "Food", "Bills"],
    "amount": [200, 150, 500, 250, 1000],
    "type": ["expense", "expense", "expense", "expense", "expense"]
})

# Add income data
income_data = pd.DataFrame({
    "date": ["2026-04-01", "2026-04-03"],
    "category": ["Salary", "Freelance"],
    "amount": [10000, 2000],
    "type": ["income", "income"]
})

# Combine both
data = pd.concat([data, income_data], ignore_index=True)

# ----------------------------
# 2. Dashboard Calculations
# ----------------------------
total_income = data[data["type"] == "income"]["amount"].sum()
total_expense = data[data["type"] == "expense"]["amount"].sum()
balance = total_income - total_expense

# ----------------------------
# 3. Category-wise Expense
# ----------------------------
category_expense = data[data["type"] == "expense"].groupby("category")["amount"].sum()

# ----------------------------
# 4. Display Dashboard
# ----------------------------
print("\n====== 💰 PERSONAL FINANCE DASHBOARD ======\n")

print(f"Total Income  : ₹{total_income}")
print(f"Total Expense : ₹{total_expense}")
print(f"Balance       : ₹{balance}")

print("\n--- 📊 Category-wise Expenses ---")
print(category_expense)

# ----------------------------
# 5. Add New Transaction
# ----------------------------
choice = input("\nDo you want to add a new transaction? (yes/no): ")

if choice.lower() == "yes":
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    t_type = input("Type (income/expense): ")

    new_row = pd.DataFrame({
        "date": [date],
        "category": [category],
        "amount": [amount],
        "type": [t_type]
    })

    data = pd.concat([data, new_row], ignore_index=True)

    print("\n✅ Transaction Added Successfully!")

# ----------------------------
# 6. Updated Dashboard
# ----------------------------
total_income = data[data["type"] == "income"]["amount"].sum()
total_expense = data[data["type"] == "expense"]["amount"].sum()
balance = total_income - total_expense

print("\n====== 🔄 UPDATED DASHBOARD ======\n")
print(f"Total Income  : ₹{total_income}")
print(f"Total Expense : ₹{total_expense}")
print(f"Balance       : ₹{balance}")

# ----------------------------
# 7. Saving Data (Optional)
# ----------------------------
data.to_csv("finance_data.csv", index=False)
print("\n📁 Data saved to finance_data.csv")