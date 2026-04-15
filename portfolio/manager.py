
import json, os
FILE = "portfolio.json"

def load_portfolio():
    if not os.path.exists(FILE):
        return {"balance": 1000, "positions": []}
    return json.load(open(FILE))

def save_portfolio(data):
    json.dump(data, open(FILE,"w"), indent=4)
