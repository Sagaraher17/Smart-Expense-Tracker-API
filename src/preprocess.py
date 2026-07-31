import pandas as pd


def clean_dataset(df):
    """
    Clean and preprocess the expense dataset.
    """

    print("=" * 60)
    print("DATA CLEANING")
    print("=" * 60)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove rows with missing critical values
    df = df.dropna(subset=[
        "Date",
        "Category",
        "Amount",
        "Type"
    ])

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Convert Amount to numeric
    df["Amount"] = pd.to_numeric(df["Amount"])

    # Standardize text columns
    df["Category"] = (
        df["Category"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    df["Type"] = (
        df["Type"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    df["PaymentMethod"] = (
        df["PaymentMethod"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    # Feature Engineering
    df["Month"] = df["Date"].dt.month_name()
    df["Day"] = df["Date"].dt.day
    df["Weekday"] = df["Date"].dt.day_name()

    print("\nCleaning completed successfully!")

    return df