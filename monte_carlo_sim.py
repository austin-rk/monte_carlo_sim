
import requests
import os
from alpha_vantage.timeseries import TimeSeries
from dotenv import load_dotenv
load_dotenv()

alpha_vantage_api = os.getenv("ALPHA_VANTAGE_API_KEY")

#predict reliance steel stock for now
ts = TimeSeries(key='alpha_vantage_api')
def get_stock_data(symbol, interval='1min', outputsize='compact'):

    url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval={interval}&outputsize={outputsize}&apikey={alpha_vantage_api}'
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Error fetching data: {response.status_code} - {response.text}")

if __name__ == "__main__":
    try:
        stock_data = get_stock_data('RS')
        print(stock_data)
    except Exception as e:
        print(f"An error occurred: {e}")