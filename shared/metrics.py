"""
Performance metrics for QSL Foundation I.

Every metric here matches what the server-side Research Panels compute.
Same formulas, same conventions, same results.
"""

import numpy as np
import pandas as pd


def cagr(returns: pd.Series) -> float:
    """
    Compound Annual Growth Rate.

    Args:
        returns: Daily returns series (decimal, not percent)

    Returns:
        Annualized return as decimal (e.g., 0.10 = 10%)
    """
    if len(returns) < 2:
        return 0.0
    cumulative = (1 + returns).prod()
    years = len(returns) / 252
    if years <= 0 or cumulative <= 0:
        return 0.0
    return cumulative ** (1 / years) - 1


def max_drawdown(returns: pd.Series) -> float:
    """
    Maximum drawdown (negative number).

    Returns the worst peak-to-trough decline as a decimal.
    Example: -0.55 means a 55% drawdown.
    """
    cumulative = (1 + returns).cumprod()
    running_max = cumulative.cummax()
    drawdowns = cumulative / running_max - 1
    return float(drawdowns.min())


def sharpe_ratio(returns: pd.Series, risk_free: float = 0.0) -> float:
    """
    Annualized Sharpe ratio.

    Args:
        returns: Daily returns series
        risk_free: Annual risk-free rate (default 0.0)

    Returns:
        Sharpe ratio (annualized)
    """
    if len(returns) < 2 or returns.std() == 0:
        return 0.0
    daily_rf = (1 + risk_free) ** (1/252) - 1
    excess = returns - daily_rf
    return float(excess.mean() / excess.std() * np.sqrt(252))


def sortino_ratio(returns: pd.Series, risk_free: float = 0.0) -> float:
    """
    Annualized Sortino ratio (penalizes only downside volatility).
    """
    if len(returns) < 2:
        return 0.0
    daily_rf = (1 + risk_free) ** (1/252) - 1
    excess = returns - daily_rf
    downside = excess[excess < 0]
    if len(downside) == 0 or downside.std() == 0:
        return 0.0
    return float(excess.mean() / downside.std() * np.sqrt(252))


def calmar_ratio(returns: pd.Series) -> float:
    """
    Calmar ratio: CAGR / |max drawdown|.
    """
    dd = max_drawdown(returns)
    if dd == 0:
        return 0.0
    return cagr(returns) / abs(dd)


def benchmark_comparison(strategy_returns: pd.Series, benchmark_returns: pd.Series) -> pd.DataFrame:
    """
    Compare strategy vs benchmark across all key metrics.

    Returns a DataFrame with metrics as rows and Strategy/Benchmark as columns.
    """
    metrics = {}
    for name, rets in [('Strategy', strategy_returns), ('Benchmark', benchmark_returns)]:
        metrics[name] = {
            'CAGR': f"{cagr(rets):.1%}",
            'Max Drawdown': f"{max_drawdown(rets):.1%}",
            'Sharpe Ratio': f"{sharpe_ratio(rets):.3f}",
            'Sortino Ratio': f"{sortino_ratio(rets):.3f}",
            'Calmar Ratio': f"{calmar_ratio(rets):.3f}",
        }
    return pd.DataFrame(metrics)


def deflated_sharpe_ratio(observed_sharpe: float, n_trials: int,
                          T: int, skew: float, kurt: float) -> float:
    """
    Deflated Sharpe Ratio (Bailey and Lopez de Prado, 2014).

    Adjusts the observed Sharpe for multiple testing, track record length,
    and non-normal return distribution.

    Args:
        observed_sharpe: The Sharpe ratio you measured
        n_trials: Total number of strategy variations tested
        T: Number of return observations
        skew: Skewness of the return distribution
        kurt: Excess kurtosis of the return distribution

    Returns:
        DSR value. > 1.96 is statistically significant at 95% confidence.
    """
    from scipy.stats import norm

    if n_trials <= 0 or T <= 0:
        return 0.0

    # Expected maximum Sharpe from n_trials independent tests
    e_max_sharpe = norm.ppf(1 - 1 / n_trials) if n_trials > 1 else 0.0

    # Standard error of the Sharpe estimate
    se = np.sqrt((1 - skew * observed_sharpe + (kurt - 1) / 4 * observed_sharpe**2) / T)

    if se == 0:
        return 0.0

    dsr = (observed_sharpe - e_max_sharpe) / se
    return float(dsr)
