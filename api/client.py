from pprint import pprint
import json, ssl, requests
from urllib import parse, request

from .constants import CURRENCIES_IDS
from .config import CMC_API_KEY, TIMEOUT_REQUEST


def get_latest_quotes():
    currencies_str = ",".join(str(id) for id in CURRENCIES_IDS)

    url = f"https://pro-api.coinmarketcap.com/v3/cryptocurrency/quotes/latest"
    params = parse.urlencode({"id": currencies_str, "convert": "USD"})
    headers = {"Accept": "application/json", "X-CMC_PRO_API_KEY": CMC_API_KEY}

    response = requests.get(url=url, params=params, headers=headers, timeout=TIMEOUT_REQUEST)
    # response = requests.get(url=url, params=params, timeout=TIMEOUT_REQUEST)
    
    response.raise_for_status()
    return response.json()
