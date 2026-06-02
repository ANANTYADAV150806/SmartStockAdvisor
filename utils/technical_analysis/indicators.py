import ta

def add_indicators(df):

    df['RSI'] = ta.momentum.RSIIndicator(
        close=df['Close']
    ).rsi()

    macd = ta.trend.MACD(df['Close'])

    df['MACD'] = macd.macd()

    df['MACD_SIGNAL'] = macd.macd_signal()

    bollinger = ta.volatility.BollingerBands(
        df['Close']
    )

    df['BB_UPPER'] = bollinger.bollinger_hband()

    df['BB_LOWER'] = bollinger.bollinger_lband()

    return df
