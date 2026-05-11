from src.data_collection import fetch_stock_data
from src.data_cleaning import clean_stock_data
from src.analysis import (
    calculate_daily_returns,
    calculate_moving_averages,
    calculate_volatility,
    highest_lowest_prices,
    generate_summary
)
from src.visualization import (
    plot_stock_price,
    plot_moving_averages,
    plot_return_distribution
)
from src.report_generator import generate_report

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
        print("\nData shape:\n", data.shape)
        print("\nData columns:\n", data.columns)
        print("\nData info:\n", data.info())
        print("\nData description:\n", data.describe())
        print("\nData head:\n", data.head())
        print("\nData tail:\n", data.tail())

    # Clean Data
    data = clean_stock_data(data, ticker)
    print("\nData cleaned successfully!")
    print(data.head())
    print("\nData shape:\n", data.shape)
    print("\nData columns:\n", data.columns)
    print("\nData info:\n", data.info())
    print("\nData description:\n", data.describe())
    print("\nData head:\n", data.head())
    print("\nData tail:\n", data.tail())

    # Analysis
    data = calculate_daily_returns(data)

    data = calculate_moving_averages(data)

    volatility = calculate_volatility(data)

    highest, lowest = highest_lowest_prices(data)

    summary = generate_summary(
        data,
        volatility,
        highest,
        lowest
    )

    # Print Summary
    print("\n" + "="*30)
    print("      ANALYSIS SUMMARY")
    print("="*30)

    for key, value in summary.items():
        if "Price" in key:
            print(f" {key:20} : ${value:>8.2f}")
        elif "Volatility" in key:
            print(f" {key:20} : {value:>9.4f}")
        else:
            print(f" {key:20} : {value:>9}")
    
    print("="*30 + "\n")

    # Visualizations
    plot_stock_price(data, ticker)

    plot_moving_averages(data, ticker)

    plot_return_distribution(data, ticker)

    # Generate Report
    generate_report(data, summary, ticker)

if __name__ == "__main__":
    main()