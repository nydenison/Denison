
import ccxt
import pandas as pd
from config.settings import SYMBOL, TIMEFRAME

exchange = ccxt.binance()

def fetch_ohlcv(limit=100):
    ohlcv = exchange.fetch_ohlcv(SYMBOL, timeframe=TIMEFRAME, limit=limit)
    return pd.DataFrame(ohlcv, columns=["timestamp","open","high","low","close","volume"])
