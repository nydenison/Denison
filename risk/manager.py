
MAX_RISK_PER_TRADE = 0.02
STOP_LOSS_PCT = 0.03

def calculate_position_size(balance, price):
    return (balance * MAX_RISK_PER_TRADE) / (price * STOP_LOSS_PCT)

def apply_risk(signal, portfolio, price):
    if signal == "BUY":
        return {"action": "BUY", "size": calculate_position_size(portfolio["balance"], price)}
    elif signal == "SELL":
        return {"action": "SELL", "size": "ALL"}
    return {"action": "HOLD"}
