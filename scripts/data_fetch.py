# ===============================
# Data Collection
# ===============================

import yfinance as yf
import pandas as pd
from datetime import datetime


#Fetch stock data for 3 tickers
tickers = ['AAPL', 'MSFT', 'GOOGL']  

data = yf.download(
    tickers,
    start='2018-01-01',
    end=datetime.today().strftime('%Y-%m-%d'),
    auto_adjust=True
)

prices = data['Close']   

prices.to_csv('../data/stock_data.csv')

print(prices.head())
print(prices.shape)


