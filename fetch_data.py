import requests
import time

_cache = {
    "value": None,
    "time": 0
}

def get_bitcoin_price():

    global _cache

    # reuse cached value for 10 seconds
    if time.time() - _cache["time"] < 10:
        return _cache["value"]

    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        price = data.get("bitcoin", {}).get("usd")

        if price is not None:
            _cache["value"] = price
            _cache["time"] = time.time()
            return price

        return _cache["value"]

    except:
        return _cache["value"]