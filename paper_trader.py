"""
===============================================================================
QUANT GAZE INC. — PAPER TRADING ACCOUNT ENGINE
===============================================================================
Manages simulated paper trading balance, execution ledger, open positions,
and real-time P&L tracking stored in a persistent portfolio JSON ledger.

Produced by Quantum Gaze Software Inc.
===============================================================================
"""

import sys
import os
import json
import logging
from datetime import datetime

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("PaperTrader")

LEDGER_FILE = "portfolio.json"

class PaperTrader:
    """Simulated Paper Trading Account Ledger & Order Execution."""

    def __init__(self, initial_balance: float = 100000.0):
        self.ledger_file = LEDGER_FILE
        self.data = self._load_ledger(initial_balance)

    def _load_ledger(self, initial_balance: float) -> dict:
        if os.path.exists(self.ledger_file):
            try:
                with open(self.ledger_file, "r") as f:
                    return json.load(f)
            except Exception:
                pass
        return {
            "cash": initial_balance,
            "equity": initial_balance,
            "positions": {},
            "trade_history": []
        }

    def _save_ledger(self):
        with open(self.ledger_file, "w") as f:
            json.dump(self.data, f, indent=4)

    def buy(self, ticker: str, shares: int, price: float):
        total_cost = shares * price
        if total_cost > self.data["cash"]:
            logger.error(f"Insufficient funds! Needed ${total_cost:.2f}, Available: ${self.data['cash']:.2f}")
            return False

        self.data["cash"] -= total_cost
        curr_pos = self.data["positions"].get(ticker, {"shares": 0, "avg_price": 0.0})
        new_shares = curr_pos["shares"] + shares
        new_avg = ((curr_pos["shares"] * curr_pos["avg_price"]) + total_cost) / new_shares
        self.data["positions"][ticker] = {"shares": new_shares, "avg_price": round(new_avg, 2)}

        trade_record = {
            "type": "BUY",
            "ticker": ticker,
            "shares": shares,
            "price": price,
            "timestamp": datetime.now().isoformat()
        }
        self.data["trade_history"].append(trade_record)
        self._save_ledger()

        print(f"🟢 [PAPER TRADE EXECUTED] BOUGHT {shares} shares of {ticker} @ ${price:.2f} (Total: ${total_cost:,.2f})")
        print(f"💰 Remaining Cash: ${self.data['cash']:,.2f}")
        return True

    def sell(self, ticker: str, shares: int, price: float):
        curr_pos = self.data["positions"].get(ticker, {"shares": 0, "avg_price": 0.0})
        if curr_pos["shares"] < shares:
            logger.error(f"Cannot sell {shares} shares of {ticker}. Currently holding: {curr_pos['shares']}")
            return False

        total_proceeds = shares * price
        self.data["cash"] += total_proceeds
        curr_pos["shares"] -= shares
        if curr_pos["shares"] == 0:
            del self.data["positions"][ticker]
        else:
            self.data["positions"][ticker] = curr_pos

        trade_record = {
            "type": "SELL",
            "ticker": ticker,
            "shares": shares,
            "price": price,
            "timestamp": datetime.now().isoformat()
        }
        self.data["trade_history"].append(trade_record)
        self._save_ledger()

        print(f"🔴 [PAPER TRADE EXECUTED] SOLD {shares} shares of {ticker} @ ${price:.2f} (Proceeds: ${total_proceeds:,.2f})")
        print(f"💰 Total Cash: ${self.data['cash']:,.2f}")
        return True

    def get_summary(self):
        print("\n" + "=" * 65)
        print("💼 QUANT GAZE INC. — PAPER TRADING ACCOUNT SUMMARY")
        print("=" * 65)
        print(f"💵 Available Cash : ${self.data['cash']:,.2f}")
        print("📊 Open Positions :")
        if not self.data["positions"]:
            print("   (No open positions)")
        else:
            for t, p in self.data["positions"].items():
                print(f"   • {t}: {p['shares']} shares @ ${p['avg_price']:.2f}/share")
        print(f"📜 Total Trades Executed: {len(self.data['trade_history'])}")
        print("=" * 65 + "\n")

if __name__ == "__main__":
    trader = PaperTrader(initial_balance=100000.0)
    trader.buy("AAPL", 50, 150.00)
    trader.buy("NVDA", 10, 120.00)
    trader.get_summary()
