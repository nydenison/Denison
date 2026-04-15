
import json, os
from datetime import datetime
FILE = "trade_history.json"

def load_history():
    if not os.path.exists(FILE): return []
    return json.load(open(FILE))

def save_history(data):
    json.dump(data, open(FILE,"w"), indent=4)

def record_trade(action, price, size, pnl=0):
    history = load_history()
    history.append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "price": price,
        "size": size,
        "pnl": pnl
    })
    save_history(history)
