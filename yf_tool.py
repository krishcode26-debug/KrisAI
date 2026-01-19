import requests
# requests.get = lambda *args, **kwargs: requests.api.get(*args, verify=False, **kwargs)
from dotenv import load_dotenv
# 🔐 Load environment variables
load_dotenv()
from requests.packages.urllib3.exceptions import InsecureRequestWarning

# Disable SSL warnings
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

# Patch requests.Session to ignore SSL globally
_old_request = requests.Session.request

def _request_no_ssl(self, *args, **kwargs):
    kwargs['verify'] = False  # disable SSL verification
    return _old_request(self, *args, **kwargs)

requests.Session.request = _request_no_ssl
#import pandas_datareader.data as web

#df = web.DataReader("AAPL", "stooq")
#print(df.head())

#import pandas_datareader.data as web

#symbol = input("Enter stock ticker symbol (e.g., AAPL): ").strip().upper()
#source = input("Enter data source (default: stooq): ").strip() or "stooq"

#try:
#    df = web.DataReader(symbol, source)
#    print(df.head())
#except Exception as e:
#    print(f"Error fetching data: {e}")

import pandas_datareader.data as web

symbol = input("Enter stock ticker (e.g., AAPL / RELIANCE.NS): ").strip().upper()
#api_key = input("Enter your Alpha Vantage API key: ").strip()

try:
    df = web.DataReader(name=symbol, data_source="quandl")
    print(df.head())
except Exception as e:
    print(f"Error fetching data: {e}")

#import pandas_datareader.data as web

#symbol = input("Enter stock ticker (e.g., AAPL / RELIANCE.NS): ").strip().upper()
#api_key = input("Enter your Alpha Vantage API key: ").strip()

#try:
#    df = web.DataReader(name=symbol, data_source="av-daily", api_key=api_key)
#    print(df.head())
#except Exception as e:
#    print(f"Error fetching data: {e}")


#import pandas_datareader.data as web

#symbol = input("Enter stock ticker (e.g., AAPL / RELIANCE.NS): ").strip().upper()

#try:
#    df = web.DataReader(name=symbol, data_source="av-daily")
#    print(df.head())
#except Exception as e:
#    print(f"Error fetching data: {e}")
