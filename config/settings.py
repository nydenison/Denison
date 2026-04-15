
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("API_KEY")
SECRET = os.getenv("SECRET")

SYMBOL = "BTC/USDT"
TIMEFRAME = "1m"
