import pandas as pd


def load_and_clean_data(raw_filepath: str, processed_filepath: str = None) -> pd.DataFrame:
    """
    Loads the raw Superstore CSV, fixes data types, removes hidden duplicates,
    engineers time and profitability features, and optionally saves the cleaned CSV.
    """
    # 1. Load raw data
    df = pd.read_csv(raw_filepath, encoding="latin1")

    # 2. Fix data types
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    df["Postal Code"] = df["Postal Code"].astype(str)

    # 3. Remove hidden duplicates (excluding Row ID)
    cols_without_id = df.columns.drop("Row ID")
    df = df.drop_duplicates(subset=cols_without_id).reset_index(drop=True)

    # 4. Feature engineering
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.month
    df["Order Month Name"] = df["Order Date"].dt.month_name()
    df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Profit Margin (%)"] = ((df["Profit"] / df["Sales"]) * 100).round(2)

    # 5. Save cleaned dataset if an output path is provided
    if processed_filepath:
        df.to_csv(processed_filepath, index=False)

    return df


if __name__ == "__main__":
    cleaned_df = load_and_clean_data(
        raw_filepath="data/raw/Sample - Superstore.csv",
        processed_filepath="data/processed/superstore_cleaned.csv",
    )
    print(f"Pipeline complete! Cleaned shape: {cleaned_df.shape}")