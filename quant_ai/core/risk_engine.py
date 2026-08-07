"""
Quantitative Risk Engine: Value-at-Risk (VaR), Sharpe Ratio, Sortino Ratio, and Drawdowns.
"""
import numpy as np

class RiskEngine:
    """Calculates quantitative risk-adjusted performance metrics."""

    @staticmethod
    def sharpe_ratio(returns: np.ndarray, risk_free_rate: float = 0.04) -> float:
        if len(returns) == 0 or np.std(returns) == 0:
            return 0.0
        excess = np.mean(returns) - (risk_free_rate / 252.0)
        return float((excess / np.std(returns)) * np.sqrt(252))

    @staticmethod
    def sortino_ratio(returns: np.ndarray, risk_free_rate: float = 0.04) -> float:
        downside = returns[returns < 0]
        if len(downside) == 0 or np.std(downside) == 0:
            return 0.0
        excess = np.mean(returns) - (risk_free_rate / 252.0)
        return float((excess / np.std(downside)) * np.sqrt(252))

    @staticmethod
    def max_drawdown(equity_curve: np.ndarray) -> float:
        if len(equity_curve) == 0:
            return 0.0
        peak = np.maximum.accumulate(equity_curve)
        drawdowns = (equity_curve - peak) / peak
        return float(np.min(drawdowns))

    @staticmethod
    def value_at_risk(returns: np.ndarray, confidence: float = 0.95) -> float:
        if len(returns) == 0:
            return 0.0
        var = np.percentile(returns, (1 - confidence) * 100)
        return float(abs(var))
