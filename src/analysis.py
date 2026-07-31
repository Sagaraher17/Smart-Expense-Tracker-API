import pandas as pd


def analyze_expenses(df):

    print("\n" + "=" * 60)
    print("EXPENSE ANALYSIS")
    print("=" * 60)

    income_df = df[df["Type"] == "Income"]
    expense_df = df[df["Type"] == "Expense"]

    total_income = income_df["Amount"].sum()
    total_expense = expense_df["Amount"].sum()
    savings = total_income - total_expense

    print(f"\nTotal Income     : ₹{total_income:,.2f}")
    print(f"Total Expense    : ₹{total_expense:,.2f}")
    print(f"Total Savings    : ₹{savings:,.2f}")

    print("\nAverage Expense")
    print(f"₹{expense_df['Amount'].mean():,.2f}")

    print("\nLargest Expense")
    print(expense_df.loc[expense_df["Amount"].idxmax()])

    print("\nCategory-wise Spending")

    category_total = (
        expense_df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    print(category_total)

    print("\nMonthly Spending")

    monthly_total = (
        expense_df.groupby("Month")["Amount"]
        .sum()
    )

    print(monthly_total)

    return category_total, monthly_total