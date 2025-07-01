
import requests
import os
from alpha_vantage.timeseries import TimeSeries
from dotenv import load_dotenv
import datetime
import math

# Static data instead of API call
data = {'Meta Data': {'1. Information': 'Daily Prices (open, high, low, close) and Volumes', '2. Symbol': 'RS', '3. Last Refreshed': '2025-07-01', '4. Output Size': 'Full size', '5. Time Zone': 'US/Eastern'}, 'Time Series (Daily)': {'2025-07-01': {'1. open': '313.7550', '2. high': '322.9950', '3. low': '312.1400', '4. close': '321.0700', '5. volume': '389200'}, '2025-06-30': {'1. open': '316.3000', '2. high': '317.1800', '3. low': '313.7700', '4. close': '313.9000', '5. volume': '291266'}, '2025-06-27': {'1. open': '314.8000', '2. high': '318.1350', '3. low': '313.1300', '4. close': '316.8100', '5. volume': '580628'}, '2025-06-26': {'1. open': '312.2900', '2. high': '315.2500', '3. low': '308.3050', '4. close': '314.6500', '5. volume': '150769'}, '2025-06-25': {'1. open': '308.9600', '2. high': '310.5900', '3. low': '306.8800', '4. close': '309.0400', '5. volume': '212368'}, '2025-06-24': {'1. open': '310.0000', '2. high': '312.1500', '3. low': '307.6400', '4. close': '308.9000', '5. volume': '275735'}}}

#print(str(data)[:2000])

historical_data = []

print(data['Time Series (Daily)']['2025-07-01'])

for date in data['Time Series (Daily)']:
    date_obj = datetime.datetime.strptime(date, '%Y-%m-%d')

    historical_closes = ({'close': float(data['Time Series (Daily)'][date]['4. close'])})
    historical_data.append(historical_closes['close'])

print(historical_data)
daily_returns = [
    math.log(historical_data[i] / historical_data[i - 1])
    for i in range(1, len(historical_data))
]

print(daily_returns)

# Calculate mean using list comprehension and sum/len
mean_daily_return = sum([r for r in daily_returns]) / len(daily_returns) if daily_returns else 0

print(mean_daily_return)


