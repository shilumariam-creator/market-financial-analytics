# ===============================
# Risk Metrics
# ===============================


import pandas as pd
import numpy as np

portfolio_returns = pd.read_csv(
    "../data/portfolio_returns.csv",
    index_col=0,
    parse_dates=True
)

# 95% Historical VaR
VaR_95 = np.percentile(portfolio_returns, 5)
ES_95 = portfolio_returns[portfolio_returns <= VaR_95].mean()

print(f"95% Value at Risk (VaR): {VaR_95:.2%}")
print(f"95% Expected Shortfall (ES): {ES_95.iloc[0]:.2%}")


# ===============================
# Scenario Analysis (Simple)
# ===============================
# Example: Market shock - 10% drop

shock_factor = -0.10
shocked_returns = portfolio_returns + shock_factor
shocked_mean = shocked_returns.mean() * 252
print(f"Portfolio Return under 10% shock: {shocked_mean.iloc[0]:.2%}")

