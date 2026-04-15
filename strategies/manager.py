
from strategies.ma_strategy import ma_signal
from strategies.rsi_strategy import rsi_signal

def combined_signal(df):
    signals = [ma_signal(df), rsi_signal(df)]
    if signals.count("BUY") > signals.count("SELL"):
        return "BUY"
    elif signals.count("SELL") > signals.count("BUY"):
        return "SELL"
    return "HOLD"
