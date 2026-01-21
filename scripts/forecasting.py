# ===============================
# Forecasting
# ===============================
# Example: Linear Regression to forecast next-day return for AAPL

import pandas as pd

returns = pd.read_csv(
    "../data/returns.csv",
    index_col=0,
    parse_dates=True
)

from sklearn.linear_model import LinearRegression

df_returns = returns[['AAPL']].copy()
df_returns['Prev_Return'] = df_returns['AAPL'].shift(1)
df_returns.dropna(inplace=True)
print(df_returns.head())

X = df_returns[['Prev_Return']].values
y = df_returns['AAPL'].values

lr_model = LinearRegression()
lr_model.fit(X, y)


print(f"Slope (m): {lr_model.coef_[0]}")
print(f"Intercept (b): {lr_model.intercept_}")

next_day_pred = lr_model.predict([[df_returns['Prev_Return'].iloc[-1]]])
print(f"Predicted next-day return for AAPL: {next_day_pred[0]:.2%}")

# Example: Random Forest

from sklearn.ensemble import RandomForestRegressor
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X, y)
rf_pred = rf_model.predict([[df_returns['Prev_Return'].iloc[-1]]])

print(f"Random Forest predicted next-day return for AAPL: {rf_pred[0]:.2%}")