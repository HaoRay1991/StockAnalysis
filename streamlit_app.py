import streamlit as st
import pandas as pd
import yfinance as yf
from datetime import date, timedelta

st.title("\ud83d\udcc8 Stock Analysis App")

ticker = st.text_input("Enter a stock ticker", "AAPL")
start_date = st.date_input("Start date", date.today() - timedelta(days=365))
end_date = st.date_input("End date", date.today())

if start_date > end_date:
    st.error("Error: End date must fall after start date.")
else:
    data = yf.download(ticker, start=start_date, end=end_date)
    if data.empty:
        st.warning("No data found. Try a different ticker or time range.")
    else:
        st.subheader("Recent data")
        st.write(data.tail())

        st.subheader("Closing price")
        st.line_chart(data["Close"])

        data["MA20"] = data["Close"].rolling(window=20).mean()
        st.subheader("20-day moving average")
        st.line_chart(data[["Close", "MA20"]])
