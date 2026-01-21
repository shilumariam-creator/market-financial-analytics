# ===============================
# Data Cleaning
# ===============================

import pandas as pd

# Load dataset
df = pd.read_csv('../data/stock_data.csv', index_col=0, parse_dates=True)
print(df.head())

#Check for missing values
print(df.isnull().sum())


 #Handle missing values (forward fill)
df.ffill(inplace=True)
df.dropna(inplace=True)

#Save cleaned dataset
df.to_csv('../data/stock_data_clean.csv')
print("Cleaned data saved to stock_data_clean.csv")
