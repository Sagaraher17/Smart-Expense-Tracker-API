from src.load_data import load_dataset, inspect_dataset
from src.preprocess import clean_dataset
from src.analysis import analyze_expenses
from src.visualization import create_visualizations

# Load dataset
df = load_dataset("data/expenses.csv")

# Inspect dataset
inspect_dataset(df)

# Clean dataset
clean_df = clean_dataset(df)

# Save cleaned dataset
clean_df.to_csv("data/cleaned_expenses.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Analyze
category_total, monthly_total = analyze_expenses(clean_df)

create_visualizations(
    category_total,
    monthly_total
)

category_total, monthly_total = analyze_expenses(clean_df)

create_visualizations(
    category_total,
    monthly_total
)