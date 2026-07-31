import os
import matplotlib.pyplot as plt


def create_visualizations(category_total, monthly_total):
    """
    Create and save charts for the expense tracker.
    """

    os.makedirs("outputs/charts", exist_ok=True)

    # -----------------------------
    # Bar Chart
    # -----------------------------
    plt.figure(figsize=(10, 5))

    category_total.plot(kind="bar")

    plt.title("Expense by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")
    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("outputs/charts/category_spending.png")

    plt.close()

    # -----------------------------
    # Pie Chart
    # -----------------------------
    plt.figure(figsize=(7, 7))

    category_total.plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.ylabel("")

    plt.title("Expense Distribution")

    plt.tight_layout()

    plt.savefig("outputs/charts/expense_distribution.png")

    plt.close()

    # -----------------------------
    # Monthly Trend
    # -----------------------------
    plt.figure(figsize=(8, 5))

    monthly_total.plot(
        kind="line",
        marker="o"
    )

    plt.title("Monthly Expense Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount (₹)")
    plt.grid(True)

    plt.tight_layout()

    plt.savefig("outputs/charts/monthly_trend.png")

    plt.close()

    print("\nCharts saved successfully!")