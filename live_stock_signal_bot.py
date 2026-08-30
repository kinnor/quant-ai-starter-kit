"""
===============================================================================
QUANT GAZE INC. — LIVE REAL-TIME STOCK SIGNAL & EXECUTION BOT
===============================================================================
Monitors real-time stock price action, generating actionable trade signals
with exact Entry Price, Stop-Loss Level, Take-Profit Targets, and Risk:Reward ratios.

Produced by Quantum Gaze Software Inc.
===============================================================================
"""

import sys
import os
import ssl
import json
import logging
import numpy as np
import pandas as pd
from datetime import datetime

# TLS certificate verification stays ON by default. Some locked-down corporate
# networks intercept TLS and break yfinance; ONLY in that case, and knowing the
# risk, set QUANT_AI_INSECURE_SSL=1 to disable verification.
if os.environ.get("QUANT_AI_INSECURE_SSL") == "1":
    ssl._create_default_https_context = ssl._create_unverified_context

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

import yfinance as yf

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("LiveSignalBot")

class LiveStockSignalBot:
    """Generates precise entry, stop-loss, and take-profit targets for stocks."""

    def __init__(self, tickers: list = None, risk_reward_ratio: float = 2.0, stop_loss_pct: float = 0.02):
        self.tickers = tickers or ["NVDA", "AAPL", "TSLA", "MSFT", "AMD", "SPY"]
        self.rr_ratio = risk_reward_ratio
        self.stop_loss_pct = stop_loss_pct

    def generate_trade_signal(self, ticker: str) -> dict:
        try:
            df = yf.download(ticker, period="3mo", interval="1d", progress=False)
            if df.empty or len(df) < 20:
                raise ValueError("No data")
            data_source = "LIVE (yfinance)"
        except Exception:
            # Offline fallback: SYNTHETIC price path so the demo still runs without
            # market access. Output is explicitly labelled SIMULATED — it must never
            # be presented as real market data.
            logger.warning("[%s] Live market data unavailable — using SIMULATED demo data.", ticker)
            dates = pd.date_range(end=datetime.now(), periods=60, freq="B")
            np.random.seed(abs(hash(ticker)) % 1000)
            returns = np.random.normal(0.0015, 0.018, size=len(dates))
            price_path = 120.0 * np.exp(np.cumsum(returns))
            df = pd.DataFrame({'Close': price_path, 'High': price_path*1.01, 'Low': price_path*0.99}, index=dates)
            data_source = "SIMULATED (market data unavailable)"

        close = df['Close']
        latest_price = float(close.iloc[-1].iloc[0] if isinstance(close.iloc[-1], pd.Series) else close.iloc[-1])
        
        # Technical indicators
        sma20 = float(close.rolling(20).mean().iloc[-1].iloc[0] if isinstance(close.rolling(20).mean().iloc[-1], pd.Series) else close.rolling(20).mean().iloc[-1])
        sma50 = float(close.rolling(50).mean().iloc[-1].iloc[0] if isinstance(close.rolling(50).mean().iloc[-1], pd.Series) else close.rolling(50).mean().iloc[-1])
        volatility = float(close.pct_change().rolling(20).std().iloc[-1].iloc[0] if isinstance(close.pct_change().rolling(20).std().iloc[-1], pd.Series) else close.pct_change().rolling(20).std().iloc[-1])

        # Dynamic Stop Loss & Take Profit Levels
        stop_dist = latest_price * self.stop_loss_pct
        take_profit_dist = stop_dist * self.rr_ratio

        if sma20 > sma50:
            signal_type = "BUY / LONG"
            entry_price = latest_price
            stop_loss = round(entry_price - stop_dist, 2)
            take_profit = round(entry_price + take_profit_dist, 2)
            strength = "HIGH" if (latest_price > sma20) else "MODERATE"
        else:
            signal_type = "SELL / SHORT"
            entry_price = latest_price
            stop_loss = round(entry_price + stop_dist, 2)
            take_profit = round(entry_price - take_profit_dist, 2)
            strength = "HIGH" if (latest_price < sma20) else "MODERATE"

        return {
            "ticker": ticker,
            "signal": signal_type,
            "strength": strength,
            "current_price": round(latest_price, 2),
            "entry_price": round(entry_price, 2),
            "stop_loss": stop_loss,
            "take_profit": take_profit,
            "risk_reward_ratio": f"1:{self.rr_ratio:.1f}",
            "volatility": f"{volatility*100:.2f}%",
            "data_source": data_source,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    def run_live_scan(self):
        print("\n" + "⚡" * 35)
        print("🚨 QUANT GAZE INC. — LIVE STOCK TRADE SIGNALS")
        print("⚡" * 35)

        signals = []
        for ticker in self.tickers:
            sig = self.generate_trade_signal(ticker)
            signals.append(sig)
            print(f"📌 [{sig['ticker']}] Action: {sig['signal']} ({sig['strength']})")
            print(f"   • Current Price: ${sig['current_price']:.2f}")
            print(f"   • Stop-Loss    : ${sig['stop_loss']:.2f}")
            print(f"   • Take-Profit  : ${sig['take_profit']:.2f}")
            print(f"   • Risk:Reward  : {sig['risk_reward_ratio']}")
            print(f"   • Data Source  : {sig['data_source']}")
            print("-" * 55)

        simulated = [s['ticker'] for s in signals if s['data_source'].startswith('SIMULATED')]
        if simulated:
            print("⚠️  SIMULATED DATA NOTICE: no live market data was available for "
                  f"{', '.join(simulated)} — those signals are synthetic demo output, "
                  "not real market signals.")

        # Export signals to JSON file (each record carries its data_source label)
        with open("live_signals.json", "w") as f:
            json.dump(signals, f, indent=4)

        print("💾 Signals exported to: live_signals.json\n")
        return signals

if __name__ == "__main__":
    bot = LiveStockSignalBot()
    bot.run_live_scan()
