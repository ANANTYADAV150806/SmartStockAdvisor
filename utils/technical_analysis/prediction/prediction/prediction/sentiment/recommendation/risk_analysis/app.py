import streamlit as st

from utils.stock_data import get_stock_data

from technical_analysis.indicators import add_indicators

st.title(
    "AI Smart Stock Advisor"
)

ticker = st.text_input(
    "Enter Stock Ticker",
    "AAPL"
)

if st.button("Analyze"):

    df = get_stock_data(ticker)

    df = add_indicators(df)

    st.write(df.tail())

    st.line_chart(
        df["Close"]
    )

    st.subheader(
        "Latest RSI"
    )

    st.write(
        df["RSI"].iloc[-1]
    )
    