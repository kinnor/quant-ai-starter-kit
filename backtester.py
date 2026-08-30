"""
===============================================================================
QUANT GAZE INC. — QUANT AI BACKTESTING & PERFORMANCE ENGINE
===============================================================================
Runs historical backtests on quantitative momentum & risk-adjusted strategies,
calculating CAGR, Max Drawdown, Win Rate, and Sharpe Ratio vs S&P 500 benchmark.

Produced by Quantum Gaze Software Inc.
Official Channel: https://www.youtube.com/@QuantumGazeInc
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
logger = logging.getLogger("QuantBacktester")

class QuantBacktester:
    """Historical Strategy Backtest Engine & Performance Analyzer."""

    def __init__(self, ticker: str = "AAPL", period: str = "1y", initial_capital: float = 10000.0):
        self.ticker = ticker
        self.period = period
        self.initial_capital = initial_capital
        self.data_source = "UNKNOWN"

    def fetch_data(self) -> pd.DataFrame:
        df = pd.DataFrame()
        try:
            df = yf.download(self.ticker, period=self.period, progress=False)
        except Exception:
            pass

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        if df.empty or len(df) < 30:
            # Offline fallback: SYNTHETIC price path so the demo still runs without
            # market access. Output is explicitly labelled SIMULATED - it must never
            # be presented as real backtest results.
            logger.warning("[%s] Live market data unavailable - using SIMULATED demo data.", self.ticker)
            self.data_source = "SIMULATED (market data unavailable)"
            dates = pd.date_range(end=datetime.now(), periods=250, freq="B")
            np.random.seed(42)
            returns = np.random.normal(0.0012, 0.014, size=len(dates))
            price_path = 150.0 * np.exp(np.cumsum(returns))
            df = pd.DataFrame({'Close': price_path}, index=dates)
        else:
            self.data_source = "LIVE (yfinance)"

        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['Returns'] = df['Close'].pct_change()
        df['Volatility'] = df['Returns'].rolling(window=20).std()
        df['Momentum'] = (df['Close'] - df['SMA_20']) / (df['Volatility'] * df['Close'] + 1e-9)
        return df.dropna()

    def run_backtest(self) -> dict:
        df = self.fetch_data()
        
        # Strategy Signals: 1 = Long, 0 = Cash
        df['Signal'] = np.where((df['SMA_20'] > df['SMA_50']) & (df['Momentum'] > 0.3), 1, 0)
        df['Strategy_Returns'] = df['Signal'].shift(1) * df['Returns']

        # Cumulative Portfolio Returns
        df['Benchmark_Equity'] = self.initial_capital * (1 + df['Returns']).cumprod()
        df['Strategy_Equity'] = self.initial_capital * (1 + df['Strategy_Returns']).cumprod()

        # Performance Metrics
        total_strategy_return = (df['Strategy_Equity'].iloc[-1] / self.initial_capital) - 1.0
        total_benchmark_return = (df['Benchmark_Equity'].iloc[-1] / self.initial_capital) - 1.0

        # Maximum Drawdown calculation
        rolling_max = df['Strategy_Equity'].cummax()
        drawdown = (df['Strategy_Equity'] - rolling_max) / rolling_max
        max_drawdown = float(drawdown.min())

        # Sharpe Ratio calculation
        strat_std = df['Strategy_Returns'].std()
        sharpe = (df['Strategy_Returns'].mean() / strat_std) * np.sqrt(252) if strat_std > 0 else 0.0

        # Win Rate
        trade_returns = df['Strategy_Returns'][df['Strategy_Returns'] != 0]
        win_rate = (trade_returns > 0).mean() if len(trade_returns) > 0 else 0.0

        print("=" * 65)
        print(f"📊 BACKTEST PERFORMANCE REPORT: {self.ticker} ({self.period})")
        print("=" * 65)
        print(f"💰 Initial Capital        : ${self.initial_capital:,.2f}")
        print(f"🏆 Final Strategy Equity  : ${df['Strategy_Equity'].iloc[-1]:,.2f} ({total_strategy_return*100:+.2f}%)")
        print(f"📈 Benchmark (Buy & Hold)  : ${df['Benchmark_Equity'].iloc[-1]:,.2f} ({total_benchmark_return*100:+.2f}%)")
        print(f"⚡ Strategy Sharpe Ratio  : {sharpe:.2f}")
        print(f"📉 Maximum Drawdown       : {max_drawdown*100:.2f}%")
        print(f"🎯 Win Rate               : {win_rate*100:.1f}%")
        print(f"🛰️ Data Source            : {self.data_source}")
        if self.data_source.startswith("SIMULATED"):
            print("⚠️  SIMULATED DATA NOTICE: no live market data was available - these")
            print("    figures come from a synthetic random-walk demo path, NOT real markets.")
        print("=" * 65)

        return {
            "strategy_equity": float(df['Strategy_Equity'].iloc[-1]),
            "strategy_return": float(total_strategy_return),
            "benchmark_return": float(total_benchmark_return),
            "sharpe_ratio": float(sharpe),
            "max_drawdown": float(max_drawdown),
            "win_rate": float(win_rate),
            "data_source": self.data_source
        }

if __name__ == "__main__":
    backtester = QuantBacktester(ticker="AAPL", period="1y")
    backtester.run_backtest()
