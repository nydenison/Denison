
from fastapi import FastAPI
from core.data import fetch_ohlcv
from strategies.manager import combined_signal
from portfolio.manager import load_portfolio
from portfolio.history import load_history
from portfolio.analytics import compute_metrics,equity_curve

app=FastAPI()

@app.get("/")
def home(): return {"msg":"Denis running"}

@app.get("/signal")
def signal():
    df=fetch_ohlcv()
    return {"signal":combined_signal(df),"price":df["close"].iloc[-1]}

@app.get("/status")
def status(): return load_portfolio()

@app.get("/ohlcv")
def ohlcv(): return fetch_ohlcv().to_dict(orient="records")

@app.get("/history")
def history(): return load_history()

@app.get("/metrics")
def metrics(): return compute_metrics()

@app.get("/equity")
def equity(): return equity_curve()
