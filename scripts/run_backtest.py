"""Thin runner: python scripts/run_backtest.py [TICKER] [PERIOD]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backtester import QuantBacktester

if __name__ == "__main__":
    ticker = sys.argv[1] if len(sys.argv) > 1 else "AAPL"
    period = sys.argv[2] if len(sys.argv) > 2 else "1y"
    QuantBacktester(ticker=ticker, period=period).run_backtest()
