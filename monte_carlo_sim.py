
import requests
import os

from dotenv import load_dotenv
load_dotenv()

alpha_vantage_api = os.getenv("ALPHA_VANTAGE_API_KEY")

print(alpha_vantage_api)