# src/analysis.py

import numpy as np


def calculate_daily_returns(data):
    """
    Calculate daily returns
    """

    data['Daily Return'] = data['Close'].pct_change()

    return data


def calculate_moving_averages(data):
    """
    Calculate moving averages
    """

    data['MA_10'] = data['Close'].rolling(window=10).mean()
    data['MA_50'] = data['Close'].rolling(window=50).mean()
    data['MA_200'] = data['Close'].rolling(window=200).mean()

    return data


def calculate_volatility(data):
    """
    Calculate stock volatility
    """

    volatility = np.std(data['Daily Return'])

    return volatility


def highest_lowest_prices(data):
    """
    Find highest and lowest prices
    """

    highest_price = data['High'].max()
    lowest_price = data['Low'].min()

    return highest_price, lowest_price


def generate_summary(data, volatility, highest, lowest):
    """
    Generate final analysis summary
    """

    avg_close = data['Close'].mean()

    latest_close = data['Close'].iloc[-1]

    summary = {
        "Average Close Price": round(avg_close, 2),
        "Latest Close Price": round(latest_close, 2),
        "Volatility": round(volatility, 4),
        "Highest Price": round(highest, 2),
        "Lowest Price": round(lowest, 2)
    }

    return summary