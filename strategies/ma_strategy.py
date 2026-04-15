
def ma_signal(df):
    df["ma_short"] = df["close"].rolling(5).mean()
    df["ma_long"] = df["close"].rolling(20).mean()
    if df["ma_short"].iloc[-1] > df["ma_long"].iloc[-1]:
        return "BUY"
    elif df["ma_short"].iloc[-1] < df["ma_long"].iloc[-1]:
        return "SELL"
    return "HOLD"
