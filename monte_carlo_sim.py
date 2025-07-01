
import requests
import os
from alpha_vantage.timeseries import TimeSeries
from dotenv import load_dotenv
import datetime

load_dotenv()

alpha_vantage_api = os.getenv("ALPHA_VANTAGE_API_KEY")

#predict reliance steel stock for now
ts = TimeSeries(key='alpha_vantage_api')

raw = ts.get_daily(symbol='RS', outputsize='compact')

yest_date = datetime.datetime.now() - datetime.timedelta(days=3)
yest_date = yest_date.strftime('%Y-%m-%d')

print(raw[0][yest_date]['4. close'])
