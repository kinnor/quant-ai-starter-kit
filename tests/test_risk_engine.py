import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import numpy as np
from quant_ai.core.risk_engine import RiskEngine

def test_sharpe_ratio():
    returns = np.array([0.01, 0.02, -0.005, 0.015, 0.008])
    sharpe = RiskEngine.sharpe_ratio(returns)
    assert isinstance(sharpe, float)

def test_max_drawdown():
    equity = np.array([100, 105, 110, 95, 100, 120])
    dd = RiskEngine.max_drawdown(equity)
    assert dd < 0
    assert abs(dd - ((95 - 110) / 110)) < 1e-4

def test_value_at_risk():
    returns = np.random.normal(0, 0.02, 1000)
    var = RiskEngine.value_at_risk(returns, 0.95)
    assert var > 0
