import alpaca_trade_api as tradeapi

# authentication and connection details
api_key = 'PKCFPCIG4FO67VRMVKTPW7UZSE'
api_secret = '98QBK73BnWW5qmoBT7iCD6CHYbRLRC6jcvkzU58HAmFw'
base_url = 'https://paper-api.alpaca.markets'




  # Second Example
import os
from alpaca.data.historical import CryptoHistoricalDataClient
from alpaca.data.requests import (
    CryptoLatestQuoteRequest)

API_KEY =api_key
SECRET_KEY = api_secret

# Passing your keys raises your REST rate limit
crypto_client = CryptoHistoricalDataClient(API_KEY, SECRET_KEY)
pairs = ["BTC/USD", "ETH/USD"]


# 2. Latest bid / ask quote (useful for checking spread before ordering)
quotes = crypto_client.get_crypto_latest_quote(
    CryptoLatestQuoteRequest(symbol_or_symbols=pairs)
)
print(quotes)

