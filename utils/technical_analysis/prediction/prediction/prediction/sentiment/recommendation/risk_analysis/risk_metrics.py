import numpy as np

def calculate_volatility(df):

    returns = df['Close'].pct_change()

    return returns.std()

def sharpe_ratio(df):

    returns = df['Close'].pct_change()

    return returns.mean() / returns.std()
