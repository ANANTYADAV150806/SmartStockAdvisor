import yfinance as yf
import pandas as pd

def get_stock_data(ticker, period="5y"):

    stock = yf.Ticker(ticker)

    df = stock.history(period=period)

    df.reset_index(inplace=True)

    return df
