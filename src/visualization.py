# src/visualization.py

import matplotlib.pyplot as plt
import seaborn as sns
import os


# Create charts directory
os.makedirs("outputs/charts", exist_ok=True)


def plot_stock_price(data, ticker):

    plt.figure(figsize=(12, 6))

    plt.plot(data['Date'], data['Close'])

    plt.title(f"{ticker} Stock Closing Price")
    plt.xlabel("Date")
    plt.ylabel("Close Price")

    plt.grid(True)

    plt.savefig(f"outputs/charts/{ticker}_price_chart.png")

    plt.show()


def plot_moving_averages(data, ticker):

    plt.figure(figsize=(12, 6))

    plt.plot(data['Date'], data['Close'], label='Close Price')
    plt.plot(data['Date'], data['MA_10'], label='10-Day MA')
    plt.plot(data['Date'], data['MA_50'], label='50-Day MA')
    plt.plot(data['Date'], data['MA_200'], label='200-Day MA')

    plt.title(f"{ticker} Moving Averages")
    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.legend()

    plt.grid(True)

    plt.savefig(f"outputs/charts/{ticker}_moving_average.png")

    plt.show()


def plot_return_distribution(data, ticker):

    plt.figure(figsize=(10, 5))

    sns.histplot(data['Daily Return'].dropna(), bins=50)

    plt.title(f"{ticker} Daily Return Distribution")

    plt.savefig(f"outputs/charts/{ticker}_return_distribution.png")

    plt.show()