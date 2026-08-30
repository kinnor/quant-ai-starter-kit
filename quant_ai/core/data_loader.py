"""
Quantitative Data Ingestion Engine with SSL fallback and synthetic market data generator.
"""
import sys
import ssl
import logging
import numpy as np
import pandas as pd
from datetime import datetime

try:
    ssl._create_default_https_context = ssl._create_unverified_context
except AttributeError:
    pass

import yfinance as yf

logger = logging.getLogger("DataLoader")

class DataLoader:
    """Robust market data loader with automatic error handling."""

    @staticmethod
    def load_history(ticker: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
        df = pd.DataFrame()
        try:
            df = yf.download(ticker, period=period, interval=interval, progress=False)
        except Exception as e:
            logger.warning(f"Live data fetch error for {ticker}: {e}")

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        if df.empty or len(df) < 20:
            # Offline fallback: SYNTHETIC path, explicitly labelled SIMULATED.
            logger.warning("[%s] Live market data unavailable - using SIMULATED demo data.", ticker)
            dates = pd.date_range(end=datetime.now(), periods=120, freq="B")
            np.random.seed(abs(hash(ticker)) % 1000)
            returns = np.random.normal(0.001, 0.015, size=len(dates))
            price_path = 150.0 * np.exp(np.cumsum(returns))
            df = pd.DataFrame({'Close': price_path, 'High': price_path*1.01, 'Low': price_path*0.99}, index=dates)
            df.attrs["data_source"] = "SIMULATED (market data unavailable)"
        else:
            df.attrs["data_source"] = "LIVE (yfinance)"

        return df
