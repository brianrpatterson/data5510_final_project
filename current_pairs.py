from collections import defaultdict
import os
from alpaca.trading.client import TradingClient
from alpaca.trading.enums import AssetClass, AssetStatus
from alpaca.trading.requests import GetAssetsRequest

trading_client = TradingClient(
    'PKCFPCIG4FO67VRMVKTPW7UZSE',
    '98QBK73BnWW5qmoBT7iCD6CHYbRLRC6jcvkzU58HAmFw',
    paper=True,
)

# Query active crypto assets
assets = trading_client.get_all_assets(
    GetAssetsRequest(asset_class=AssetClass.CRYPTO, status=AssetStatus.ACTIVE)
)

# Keep only pairs actually enabled for trading
tradable_assets = [a for a in assets if a.tradable]

# Group pairs by quote currency (USD, USDC, USDT, BTC)
by_quote = defaultdict(list)
for a in tradable_assets:
  if "/" in a.symbol:
    base, quote = a.symbol.split("/")
    by_quote[quote].append(a.symbol)

for quote, pairs in sorted(by_quote.items()):
  print(f"{quote} pairs ({len(pairs)}): {sorted(pairs)}")