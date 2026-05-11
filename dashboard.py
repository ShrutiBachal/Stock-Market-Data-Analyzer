# dashboard.py

import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

st.title("📈 Stock Market Data Analyzer")

ticker = st.text_input("Enter Stock Ticker", "AAPL")

start_date = st.date_input("Start Date")

end_date = st.date_input("End Date")

if st.button("Analyze"):

    data = yf.download(ticker, start=start_date, end=end_date)

    # Fix MultiIndex columns
    data.columns = data.columns.get_level_values(0)

    # Convert index to normal column
    data.reset_index(inplace=True)

    st.subheader("Raw Stock Data")

    st.dataframe(data)

    # Closing price chart
    fig = px.line(
        data,
        x = "Date",
        y = "Close",
        title=f"{ticker} Closing Price"
    )

    st.plotly_chart(fig)

    # Moving averages
    data['MA_10'] = data['Close'].rolling(10).mean()

    data['MA_50'] = data['Close'].rolling(50).mean()

    fig2 = px.line(
        data,
        x = "Date",
        y = ["Close", "MA_10", "MA_50"],
        title="Moving Averages"
    )

    st.plotly_chart(fig2)

    # Daily returns
    data['Daily Return'] = data['Close'].pct_change()

    st.subheader("Daily Returns")

    st.write(data['Daily Return'].describe())