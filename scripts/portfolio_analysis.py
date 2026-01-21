# ===============================
# Portfolio Analysis Example
# ===============================


import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Load the returns saved by eda.py
returns = pd.read_csv(
    "../data/returns.csv",
    index_col=0,
    parse_dates=True
)

# Equal-weight portfolio for AAPL, MSFT, GOOGL
weights = np.array([1/3, 1/3, 1/3])

# Portfolio daily returns
portfolio_returns = returns.dot(weights)
portfolio_returns.to_csv('../data/portfolio_returns.csv')

# Annualized metrics
portfolio_mean = portfolio_returns.mean() * 252
portfolio_vol = portfolio_returns.std() * np.sqrt(252)

print(f"Portfolio Annualized Return: {portfolio_mean:.2%}")
print(f"Portfolio Annualized Volatility: {portfolio_vol:.2%}")

# Cumulative return
cumulative = (1 + portfolio_returns).cumprod()

plt.figure(figsize=(10,6))
plt.plot(cumulative, label='Portfolio')
plt.title("Portfolio Cumulative Returns")
plt.xlabel("Date")
plt.ylabel("Cumulative Return")
plt.legend()
plt.savefig('../dashboards/cumulative_returns.png')
plt.show()
