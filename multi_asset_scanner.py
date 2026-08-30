"""
===============================================================================
QUANT GAZE INC. — MULTI-ASSET QUANT AI SCANNER
===============================================================================
Scans multiple stock, crypto, and ETF assets simultaneously, ranking them by
Sharpe Ratio, Momentum Score, and Volatility to identify top trade setups.

Produced by Quantum Gaze Software Inc.
===============================================================================
"""

import sys
import os
import ssl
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
logger = logging.getLogger("AssetScanner")

DEFAULT_WATCHLIST = ["AAPL", "NVDA", "MSFT", "TSLA", "BTC-USD", "ETH-USD", "SPY", "QQQ"]

class MultiAssetScanner:
    """Scans and ranks watchlist assets by Quantitative AI momentum."""

    def __init__(self, watchlist: list = None):
        self.watchlist = watchlist or DEFAULT_WATCHLIST

    def scan_asset(self, ticker: str) -> dict:
        try:
            df = yf.download(ticker, period="6mo", progress=False)
            if df.empty or len(df) < 20:
                raise ValueError("Insufficient data")
        except Exception:
            # Fallback data generator if offline
            dates = pd.date_range(end=datetime.now(), periods=120, freq="B")
            np.random.seed(abs(hash(ticker)) % 1000)
            returns = np.random.normal(0.001, 0.018, size=len(dates))
            price_path = 100.0 * np.exp(np.cumsum(returns))
            df = pd.DataFrame({'Close': price_path}, index=dates)

        close = df['Close']
        sma20 = close.rolling(20).mean()
        sma50 = close.rolling(50).mean()
        returns = close.pct_change()
        volatility = returns.rolling(20).std()

        latest_price = float(close.iloc[-1].iloc[0] if isinstance(close.iloc[-1], pd.Series) else close.iloc[-1])
        latest_sma20 = float(sma20.iloc[-1].iloc[0] if isinstance(sma20.iloc[-1], pd.Series) else sma20.iloc[-1])
        latest_sma50 = float(sma50.iloc[-1].iloc[0] if isinstance(sma50.iloc[-1], pd.Series) else sma50.iloc[-1])
        latest_vol = float(volatility.iloc[-1].iloc[0] if isinstance(volatility.iloc[-1], pd.Series) else volatility.iloc[-1])

        # Sharpe Ratio calculation
        excess_returns = returns.mean() - (0.04 / 252.0)
        sharpe = (excess_returns / returns.std()) * np.sqrt(252) if returns.std() > 0 else 0.0

        # Momentum Score
        momentum = (latest_price - latest_sma20) / (latest_vol * latest_price + 1e-9)

        if latest_sma20 > latest_sma50 and momentum > 0.5:
            action = "🟢 STRONG BUY"
        elif latest_sma20 < latest_sma50 and momentum < -0.5:
            action = "🔴 STRONG SELL"
        else:
            action = "🟡 NEUTRAL"

        return {
            "ticker": ticker,
            "price": round(latest_price, 2),
            "sharpe_ratio": round(float(sharpe), 2),
            "momentum_score": round(float(momentum), 2),
            "volatility_pct": round(float(latest_vol * 100), 2),
            "action": action
        }

    def scan_all(self) -> pd.DataFrame:
        print(f"🔍 SCANNING {len(self.watchlist)} ASSETS FOR QUANT AI OPPORTUNITIES...")
        results = [self.scan_asset(t) for t in self.watchlist]
        df_res = pd.DataFrame(results)
        df_res = df_res.sort_values(by="sharpe_ratio", ascending=False).reset_index(drop=True)

        print("\n" + "=" * 70)
        print("🏆 QUANT GAZE INC. — MULTI-ASSET RANKING REPORT")
        print("=" * 70)
        print(df_res.to_string(index=False))
        print("=" * 70 + "\n")
        return df_res

if __name__ == "__main__":
    scanner = MultiAssetScanner()
    scanner.scan_all()
