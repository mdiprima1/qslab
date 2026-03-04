# Research Pre-Registration: SPY Buy-and-Hold Benchmark

**Date:** [Auto-filled on first run]
**Researcher:** Student (QSL Foundation I)
**Module:** 1 (Orientation)

---

## Hypothesis

SPY (S&P 500 ETF) buy-and-hold delivers approximately 10% annualized returns over long periods, but requires tolerating drawdowns exceeding 50%. This makes it the baseline that any active strategy must beat to justify additional complexity.

## What We Are Testing

This is not a strategy test — it is a benchmark establishment. We are computing the performance characteristics of the simplest possible approach: buy SPY on day one, hold forever.

## Metrics to Compute

- CAGR (compound annual growth rate)
- Maximum drawdown (worst peak-to-trough decline)
- Sharpe ratio (risk-adjusted return)
- Sortino ratio (downside-risk-adjusted return)
- Calmar ratio (return relative to worst drawdown)
- Drawdown timeline (all drawdowns exceeding 10%)

## Data

- Asset: SPY (SPDR S&P 500 ETF)
- Period: 2000-01-01 through 2024-12-31
- Source: Yahoo Finance via yfinance
- Frequency: Daily

## Expected Outcome

Based on historical knowledge:
- CAGR: approximately 10%
- Maximum drawdown: approximately -55% (2007-2009 financial crisis)
- Sharpe ratio: approximately 0.45

These numbers become the reference point for every strategy tested in this course.
