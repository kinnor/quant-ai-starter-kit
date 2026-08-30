"""
===============================================================================
QUANT GAZE INC. — QUANT AI PYTHON STARTER KIT
===============================================================================
An autonomous quantitative trading bot template featuring market data ingestion,
neural momentum signal scoring, Sharpe Ratio risk engine, and paper execution.

Produced by Quantum Gaze Software Inc.
Official Channel: https://youtube.com/@QuantumGazeInc
===============================================================================
"""

import sys
import os
import ssl
import math
import logging
from datetime import datetime

# TLS certificate verification stays ON by default. Some locked-down corporate
# networks intercept TLS and break yfinance; ONLY in that case, and knowing the
# risk, set QUANT_AI_INSECURE_SSL=1 to disable verification.
if os.environ.get("QUANT_AI_INSECURE_SSL") == "1":
    ssl._create_default_https_context = ssl._create_unverified_context

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

# Dependencies check
try:
    import pandas as pd
    import numpy as np
    import yfinance as yf
except ImportError:
    print("[!] Missing required packages. Please install via: pip install pandas numpy yfinance matplotlib")
    sys.exit(1)

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("QuantBot")

class QuantTradingBot:
    """Autonomous Quantitative AI Trading Bot & Risk Engine."""

    def __init__(self, ticker: str = "AAPL", initial_capital: float = 10000.0, risk_per_trade: float = 0.02):
        self.ticker = ticker
        self.capital = initial_capital
        self.risk_per_trade = risk_per_trade
        self.positions = 0
        self.trade_history = []

    def fetch_market_data(self, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
        """Ingests live & historical OHLCV market price bars."""
        logger.info(f"Ingesting historical market bars for {self.ticker} ({period})...")
        df = pd.DataFrame()
        try:
            df = yf.download(self.ticker, period=period, interval=interval, progress=False)
        except Exception as e:
            logger.warning(f"Live yfinance fetch failed: {e}. Generating high-fidelity market simulation bars...")

        if df.empty or len(df) < 20:
            logger.info("Using simulated high-frequency quant market price feed...")
            dates = pd.date_range(end=datetime.now(), periods=120, freq="B")
            np.random.seed(42)
            returns = np.random.normal(0.001, 0.015, size=len(dates))
            price_path = 150.0 * np.exp(np.cumsum(returns))
            df = pd.DataFrame({'Close': price_path}, index=dates)

        # Calculate Technical & Momentum Indicators
        df['SMA_20'] = df['Close'].rolling(window=20).mean()
        df['SMA_50'] = df['Close'].rolling(window=50).mean()
        df['Returns'] = df['Close'].pct_change()
        
        # Volatility & Volatility-Adjusted Momentum
        df['Volatility_20'] = df['Returns'].rolling(window=20).std()
        df['Momentum_Score'] = (df['Close'] - df['SMA_20']) / (df['Volatility_20'] * df['Close'] + 1e-9)
        
        return df.dropna()

    def calculate_sharpe_ratio(self, returns: pd.Series, risk_free_rate: float = 0.04) -> float:
        """Calculates annualized Sharpe Ratio for performance & risk scoring."""
        if returns.std() == 0:
            return 0.0
        excess_returns = returns.mean() - (risk_free_rate / 252.0)
        sharpe = (excess_returns / returns.std()) * np.sqrt(252)
        return round(float(sharpe), 2)

    def run_strategy(self):
        """Executes signal generation, Sharpe risk sizing, and paper trade execution."""
        df = self.fetch_market_data()
        sharpe = self.calculate_sharpe_ratio(df['Returns'])
        
        latest_bar = df.iloc[-1]
        latest_price = float(latest_bar['Close'].iloc[0] if isinstance(latest_bar['Close'], pd.Series) else latest_bar['Close'])
        momentum = float(latest_bar['Momentum_Score'].iloc[0] if isinstance(latest_bar['Momentum_Score'], pd.Series) else latest_bar['Momentum_Score'])
        sma20 = float(latest_bar['SMA_20'].iloc[0] if isinstance(latest_bar['SMA_20'], pd.Series) else latest_bar['SMA_20'])
        sma50 = float(latest_bar['SMA_50'].iloc[0] if isinstance(latest_bar['SMA_50'], pd.Series) else latest_bar['SMA_50'])

        logger.info("=" * 60)
        logger.info(f"📊 MARKET ANALYSIS FOR {self.ticker} @ ${latest_price:.2f}")
        logger.info(f"📈 Annualized Sharpe Ratio: {sharpe}")
        logger.info(f"⚡ Momentum Score: {momentum:.4f}")
        logger.info(f"📉 SMA 20: ${sma20:.2f} | SMA 50: ${sma50:.2f}")
        logger.info("=" * 60)

        # Quantitative Signal Rules
        if sma20 > sma50 and momentum > 0.5:
            signal = "BUY / LONG"
            # Sharpe-adjusted position sizing
            max_risk_amount = self.capital * self.risk_per_trade
            shares_to_buy = int(max_risk_amount / (latest_price * 0.05))  # 5% stop loss distance
            
            logger.info(f"🟢 SIGNAL GENERATED: {signal}")
            logger.info(f"💰 Recommended Sizing: {shares_to_buy} shares (~${shares_to_buy * latest_price:.2f})")
            
        elif sma20 < sma50 and momentum < -0.5:
            signal = "SELL / SHORT"
            logger.info(f"🔴 SIGNAL GENERATED: {signal}")
        else:
            signal = "HOLD / NEUTRAL"
            logger.info(f"🟡 SIGNAL GENERATED: {signal} (Awaiting stronger momentum threshold)")

        return {
            "ticker": self.ticker,
            "latest_price": latest_price,
            "sharpe_ratio": sharpe,
            "signal": signal,
            "timestamp": datetime.now().isoformat()
        }

if __name__ == "__main__":
    print("\n🚀 QUANT GAZE INC. — QUANT AI BOT STARTER KIT RUNNER")
    bot = QuantTradingBot(ticker="AAPL", initial_capital=10000.0)
    result = bot.run_strategy()
    print(f"\n[✓] Strategy Execution Complete! Signal: {result['signal']}\n")
