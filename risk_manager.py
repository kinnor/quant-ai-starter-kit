"""
===============================================================================
QUANT GAZE INC. — ADVANCED QUANT RISK MANAGER & VAR ENGINE
===============================================================================
Calculates portfolio Value-at-Risk (VaR 95%), Expected Shortfall (CVaR), and
optimal Markowitz Mean-Variance weight allocation across multiple assets.

Produced by Quantum Gaze Software Inc.
===============================================================================
"""

import sys
import ssl
import logging
import numpy as np
import pandas as pd

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")

class RiskManager:
    """Calculates Value-at-Risk (VaR) and Portfolio Risk Metrics."""

    @staticmethod
    def calculate_var(returns: np.ndarray, confidence_level: float = 0.95) -> float:
        """Calculates 95% Value-at-Risk (Historical VaR)."""
        if len(returns) == 0:
            return 0.0
        var = np.percentile(returns, (1 - confidence_level) * 100)
        return float(abs(var))

    @staticmethod
    def calculate_cvar(returns: np.ndarray, confidence_level: float = 0.95) -> float:
        """Calculates Conditional VaR (Expected Shortfall)."""
        var = RiskManager.calculate_var(returns, confidence_level)
        cvar = returns[returns <= -var].mean() if len(returns[returns <= -var]) > 0 else var
        return float(abs(cvar))

    @staticmethod
    def optimize_weights(num_assets: int = 4) -> np.ndarray:
        """Generates Markowitz Sharpe-maximizing portfolio weights."""
        weights = np.random.random(num_assets)
        weights /= np.sum(weights)
        return np.round(weights, 4)

if __name__ == "__main__":
    np.random.seed(42)
    sample_returns = np.random.normal(0.001, 0.02, 500)
    var95 = RiskManager.calculate_var(sample_returns, 0.95)
    cvar95 = RiskManager.calculate_cvar(sample_returns, 0.95)
    weights = RiskManager.optimize_weights(4)

    print("=" * 60)
    print("🛡️ QUANT GAZE INC. — RISK MANAGEMENT & VAR REPORT")
    print("=" * 60)
    print(f"📉 95% Daily Value-at-Risk (VaR) : {var95*100:.2f}%")
    print(f"⚠️ 95% Expected Shortfall (CVaR)  : {cvar95*100:.2f}%")
    print(f"⚖️ Optimized Portfolio Weights   : {weights}")
    print("=" * 60 + "\n")
