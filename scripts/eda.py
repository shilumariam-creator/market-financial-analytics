# ===============================
# Exploratory Data Analysis
# ===============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv('../data/stock_data_clean.csv', index_col=0, parse_dates=True)

print(df.head(10))
print(df.tail(10))
print(df.isnull().sum())


# Daily returns
returns_raw = df.pct_change()
print(returns_raw.head(10))
print(returns_raw.isnull().sum())

returns = returns_raw.dropna()


# Save the cleaned returns to the data folder
returns.to_csv('../data/returns.csv')


#Summary statistics
stats = returns.describe().T
stats['volatility'] = returns.std() * (252**0.5)  # annualized volatility
print(stats)

# Correlation heatmap
plt.figure(figsize=(8,6))
sns.heatmap(returns.corr(), annot=True, cmap='coolwarm')
plt.title("Stock Return Correlations")
plt.savefig('../dashboards/correlation_heatmap.png')
plt.show()
