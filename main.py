from src.data_collection import fetch_stock_data

def main():

    print("\n========== STOCK MARKET DATA ANALYZER ==========\n")

    # User Input
    ticker = input("Enter Stock Ticker (Example: AAPL): ").upper()

    start_date = input("Enter Start Date (YYYY-MM-DD): ")

    end_date = input("Enter End Date (YYYY-MM-DD): ")

    # Fetch Data
    data = fetch_stock_data(ticker, start_date, end_date)

    if data is None:
        print("Program terminated.")
        return
    else:
        print("\nData fetched successfully!")
        print(data.head())
        print("\nData shape:", data.shape)
        print("\nData columns:", data.columns)
        print("\nData info:", data.info())
        print("\nData description:", data.describe())
        print("\nData head:", data.head())
        print("\nData tail:", data.tail())
        
if __name__ == "__main__":
    main()