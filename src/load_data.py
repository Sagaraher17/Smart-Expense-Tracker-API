import pandas as pd

def load_dataset(file_path):
    """Load expense dataset"""
    df = pd.read_csv(file_path)
    return df


def inspect_dataset(df):
    print("=" * 60)
    print("Expense Tracker Dataset")
    print("=" * 60)

    print("\n📌 First 5 Rows")
    print(df.head())

    print("\n📌 Dataset Shape")
    print(df.shape)

    print("\n📌 Column Names")
    print(df.columns.tolist())

    print("\n📌 Data Types")
    print(df.dtypes)

    print("\n📌 Missing Values")
    print(df.isnull().sum())

    print("\n📌 Summary Statistics")
    print(df.describe())

    print("\n📌 Categories")
    print(df["Category"].unique())

    print("\n📌 Transaction Types")
    print(df["Type"].unique())