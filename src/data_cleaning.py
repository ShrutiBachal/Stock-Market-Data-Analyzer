# src/data_cleaning.py

import pandas as pd
import os


def clean_stock_data(data, ticker):
    """
    Clean stock dataset
    """

    print("\nCleaning data...")

    # Reset index if needed
    data.reset_index(inplace=True)

    # Flatten MultiIndex columns if they exist
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = [col[0] if col[1] == '' else col[0] for col in data.columns]

    # Remove duplicates
    data.drop_duplicates(inplace=True)

    # Remove missing values
    data.dropna(inplace=True)

    # Convert Date column
    data['Date'] = pd.to_datetime(data['Date'])

    # Create processed folder
    os.makedirs("data/processed", exist_ok=True)

    # Save cleaned data
    file_path = f"data/processed/{ticker}_cleaned.csv"
    data.to_csv(file_path, index=False)

    print(f"Cleaned data saved to {file_path}")

    return data