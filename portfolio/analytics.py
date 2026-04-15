
from portfolio.history import load_history

def compute_metrics():
    history = load_history()
    profits = [t.get("pnl",0) for t in history]
    wins = sum(1 for p in profits if p>0)
    return {
        "total_pnl": sum(profits),
        "win_rate": (wins/len(profits)*100) if profits else 0,
        "trades": len(profits)
    }

def equity_curve():
    history = load_history()
    equity=1000
    curve=[]
    for t in history:
        equity+=t.get("pnl",0)
        curve.append(equity)
    return curve
