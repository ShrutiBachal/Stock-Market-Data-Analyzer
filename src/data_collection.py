import yfinance as yf
import pandas as pd
import os


def fetch_stock_data(ticker, start_date, end_date):
    """
    Fetch stock data using Yahoo Finance API
    """

    print(f"\nFetching data for {ticker}...")

    data = yf.download(ticker, start=start_date, end=end_date)

    if data.empty:
        print("No data found.")
        return None

    # Create directory if not exists
    if not os.path.exists("data/raw"):
        os.makedirs("data/raw")

    # Save raw data
    file_path = f"data/raw/{ticker}_raw.csv"
    data.to_csv(file_path)

    print(f"Data saved to {file_path}")

    return data


def load_csv_data(file_path):
    """
    Load stock data from CSV file
    """

    print(f"\nLoading CSV data from {file_path}")

    data = pd.read_csv(file_path)

    return data