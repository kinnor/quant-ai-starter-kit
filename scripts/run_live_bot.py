"""
CLI Runner for Live Real-Time Stock Signal Generation.
"""
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from live_stock_signal_bot import LiveStockSignalBot

if __name__ == "__main__":
    bot = LiveStockSignalBot()
    bot.run_live_scan()
