"""
Data loading, validation, and IS/OOS splitting for QSL Foundation I.

All research in this course uses a consistent data split:
- In-Sample (IS): 2005-01-01 through 2022-12-31
- Out-of-Sample (OOS): 2023-01-01 through 2023-12-31
- Holdout: 2024-01-01 through 2025-12-31

The holdout period is reserved for Module 13. Do not use it before then.
"""

import pandas as pd
import yfinance as yf
from pathlib import Path

# --- Constants (must match server-side Research Panels) ---
IS_END = '2022-12-31'
OOS_END = '2023-12-31'
HOLDOUT_START = '2024-01-01'

SAMPLE_DIR = Path(__file__).parent.parent / 'data' / 'sample'


def load_sample(ticker: str = 'SPY') -> pd.DataFrame:
    """
    Load sample data from the data/sample/ directory.

    Returns a DataFrame with DatetimeIndex and columns:
    Open, High, Low, Close, Volume
    """
    path = SAMPLE_DIR / f'{ticker.lower()}_daily_2005_2024.csv'
    if not path.exists():
        available = [f.stem.split('_')[0].upper() for f in SAMPLE_DIR.glob('*_daily_*.csv')]
        raise FileNotFoundError(
            f"No sample data for {ticker}. Available: {', '.join(available) or 'none'}"
        )
    df = pd.read_csv(path, parse_dates=['Date'], index_col='Date')
    df = df.sort_index()
    return df


def pull_fresh(ticker: str, start: str = '2005-01-01', end: str = '2024-12-31') -> pd.DataFrame:
    """
    Download fresh data from Yahoo Finance.

    Use this for assets not included in the sample data.
    Always validate the result with validate() before using it.
    """
    df = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.droplevel(1)
    df = df.sort_index()
    return df


def validate(df: pd.DataFrame) -> dict:
    """
    Run data quality checks. Returns a dict with:
    - gaps: number of missing trading days
    - nans: number of NaN values
    - outliers: number of daily returns > 5 sigma
    - stale_count: number of days with zero price change
    - is_valid: True if data passes all basic checks
    """
    returns = df['Close'].pct_change().dropna()

    gaps = 0
    dates = df.index
    if len(dates) > 1:
        expected_days = pd.bdate_range(dates[0], dates[-1])
        gaps = len(expected_days) - len(dates)

    nans = int(df.isna().sum().sum())
    sigma_5 = returns.std() * 5
    outliers = int((returns.abs() > sigma_5).sum())
    stale_count = int((returns == 0).sum())

    is_valid = (nans == 0) and (outliers < 5) and (gaps < 20)

    return {
        'gaps': gaps,
        'nans': nans,
        'outliers': outliers,
        'stale_count': stale_count,
        'is_valid': is_valid,
        'rows': len(df),
        'date_range': f"{dates[0].strftime('%Y-%m-%d')} to {dates[-1].strftime('%Y-%m-%d')}"
    }


def split_is_oos(df: pd.DataFrame) -> tuple:
    """
    Split data into in-sample, out-of-sample, and holdout periods.

    Returns: (in_sample_df, oos_df, holdout_df)

    The holdout DataFrame is returned but should NOT be used before Module 13.
    The CLAUDE.md guardrails enforce this.
    """
    is_data = df.loc[:IS_END].copy()
    oos_data = df.loc[(df.index > IS_END) & (df.index < HOLDOUT_START)].copy()
    holdout = df.loc[HOLDOUT_START:].copy()

    return is_data, oos_data, holdout
