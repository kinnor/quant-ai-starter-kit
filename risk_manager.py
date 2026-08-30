"""
===============================================================================
QUANT GAZE INC. — ADVANCED QUANT RISK MANAGER & VAR ENGINE
===============================================================================
Calculates portfolio Value-at-Risk (VaR 95%), Expected Shortfall (CVaR), and
long-only minimum-variance weight allocation (textbook closed form).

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
    sys.stderr.reconfigure(encoding="utf-8")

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
    def optimize_weights(returns_matrix: np.ndarray) -> np.ndarray:
        """Long-only minimum-variance portfolio weights (textbook closed form).

        Solves w = (Cov^-1 . 1) / (1' . Cov^-1 . 1), clips negative weights to
        zero and renormalizes. This is the classic Markowitz minimum-variance
        portfolio on the sample covariance - deliberately simple demo math for
        education, not an alpha model or investment advice.

        Args:
            returns_matrix: array of shape (n_observations, n_assets).
        """
        returns_matrix = np.asarray(returns_matrix, dtype=float)
        if returns_matrix.ndim != 2 or returns_matrix.shape[0] < 2:
            raise ValueError("returns_matrix must be (n_obs, n_assets) with n_obs >= 2")
        cov = np.atleast_2d(np.cov(returns_matrix, rowvar=False))
        n = cov.shape[0]
        cov = cov + np.eye(n) * 1e-10  # ridge for near-singular covariances
        ones = np.ones(n)
        w = np.linalg.solve(cov, ones)
        w = np.clip(w, 0.0, None)
        if w.sum() <= 0:
            w = ones
        return np.round(w / w.sum(), 4)

if __name__ == "__main__":
    np.random.seed(42)
    sample_returns = np.random.normal(0.001, 0.02, 500)
    var95 = RiskManager.calculate_var(sample_returns, 0.95)
    cvar95 = RiskManager.calculate_cvar(sample_returns, 0.95)
    sample_matrix = np.random.normal(0.001, 0.02, size=(500, 4))
    weights = RiskManager.optimize_weights(sample_matrix)

    print("=" * 60)
    print("🛡️ QUANT GAZE INC. — RISK MANAGEMENT & VAR REPORT")
    print("=" * 60)
    print(f"📉 95% Daily Value-at-Risk (VaR) : {var95*100:.2f}%")
    print(f"⚠️ 95% Expected Shortfall (CVaR)  : {cvar95*100:.2f}%")
    print(f"⚖️ Optimized Portfolio Weights   : {weights}")
    print("=" * 60 + "\n")
