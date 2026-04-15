
import time
from core.data import fetch_ohlcv
from strategies.manager import combined_signal
from risk.manager import apply_risk
from portfolio.manager import load_portfolio
from portfolio.history import record_trade
from utils.logger import log
from utils.telegram import send_message

def run():
    log("Denis started")
    while True:
        try:
            df=fetch_ohlcv()
            price=df["close"].iloc[-1]
            portfolio=load_portfolio()
            signal=combined_signal(df)
            order=apply_risk(signal,portfolio,price)

            if order["action"]!="HOLD":
                record_trade(order["action"],price,order["size"])

            msg=f"Signal:{signal}|Price:{price}"
            log(msg)
            send_message(msg)
        except Exception as e:
            log(str(e))
        time.sleep(60)
