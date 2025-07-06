import requests
import os
from alpha_vantage.timeseries import TimeSeries
from dotenv import load_dotenv
import datetime
import math
import numpy as np
# Static data instead of API call

api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=RS&outputsize=full&apikey={api_key}'
r = requests.get(url)
data = r.json()
#print(str(data)[:2000])

historical_data = []

#print(data['Time Series (Daily)']['2025-07-01'])

for date in data['Time Series (Daily)']:
    date_obj = datetime.datetime.strptime(date, '%Y-%m-%d')

    historical_closes = ({'close': float(data['Time Series (Daily)'][date]['4. close'])})
    historical_data.append(historical_closes['close'])

#print(historical_data)

daily_returns = []

for i in range(1, len(historical_data)):
    daily_returns.append(math.log(historical_data[i] / historical_data[i - 1]))

#print(daily_returns)

# Calculate mean using list comprehension and sum/len
mean_daily_return = sum([r for r in daily_returns]) / len(daily_returns) if daily_returns else 0

std_dev = np.std(daily_returns)



def monte_carlo_sim(mean, std_d, num_sims, daily_returns, historic_data):

    predict_future_days = 1
    starting_price = historic_data[0]

    predicted_prices = []

    for i in range(int(num_sims)):
        random_shocks = np.random.normal(0, 1)
        predicted_price = starting_price * math.exp((mean - 0.5 * std_d ** 2) + std_d * random_shocks)
        predicted_prices.append(predicted_price)
    
    return predicted_prices


predictions = (monte_carlo_sim(mean_daily_return, std_dev, 10, daily_returns, historical_data))

print(predictions[:1])