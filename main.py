import os
from alpaca.data.historical import CryptoHistoricalDataClient
from alpaca.data.requests import CryptoLatestQuoteRequest
from alpaca.trading.client import TradingClient
import networkx as nx
from itertools import permutations



# authentication and connection details
api_key = 'PKY6LEE6YEYSY6WDVOG7U24IQI'
api_secret = 'AN82njcsM74X9tr5daPEKgV8jDnijaVb7tdkyqQmn2NG'
base_url = 'https://paper-api.alpaca.markets'




# Gemini was used to help with setting up the API


API_KEY =api_key
SECRET_KEY = api_secret

trading_client = TradingClient(api_key, api_secret, paper=True)
account = trading_client.get_account()
print(f"Account status: {account.status} | Buying power: {account.buying_power}")

crypto_client = CryptoHistoricalDataClient(API_KEY, SECRET_KEY)


usd_pairs = ['USDC', 'USDG', 'USDT', 'USD', 'ETH', 'SOL']
usdc_pairs = ['AAVE', 'AVAX', 'BAT', 'BCH', 'BTC', 'CRV', 'DOGE', 'DOT', 'ETH', 'GRT', 'LINK', 'LTC', 'SHIB', 'SOL', 'SUSHI', 'UNI', 'USDT', 'XTZ', 'YFI']
btc_pairs = ['BCH', 'ETH', 'LINK', 'LTC', 'UNI']


pairs = ['USDC/USD', 'USDG/USD', 'USDT/USD', 'AAVE/USDC', 'AVAX/USDC', 'BAT/USDC', 'BCH/USDC', 'BTC/USDC', 'CRV/USDC', 'DOGE/USDC', 'DOT/USDC', 'ETH/USDC', 'GRT/USDC', 'LINK/USDC', 'LTC/USDC', 'SHIB/USDC', 'SOL/USDC', 'SUSHI/USDC', 'UNI/USDC', 'USDT/USDC', 'XTZ/USDC', 'YFI/USDC', 'BTC/USD', 'ETH/USD', 'SOL/USD', 'BCH/BTC', 'ETH/BTC', 'LINK/BTC', 'LTC/BTC', 'UNI/BTC']



# btc_pairs = ['BCH', 'ETH', 'LINK', 'LTC', 'UNI']
# usd_pairs = ['AAVE', 'ADA', 'ARB', 'AVAX', 'BAT', 'BCH', 'BONK', 'BTC', 'CRV', 'DOGE', 'DOT', 'ETH', 'FIL', 'GRT', 'HYPE', 'LDO', 'LINK', 'LTC', 'ONDO', 'PAXG', 'PEPE', 'POL', 'RENDER', 'SHIB', 'SKY', 'SOL', 'SUSHI', 'TRUMP', 'UNI', 'USDC', 'USDG', 'USDT', 'WIF', 'XRP', 'XTZ', 'YFI']
# usdc_pairs = ['AAVE', 'AVAX', 'BAT', 'BCH', 'BTC', 'CRV', 'DOGE', 'DOT', 'ETH', 'GRT', 'LINK', 'LTC', 'SHIB', 'SOL', 'SUSHI', 'UNI', 'USDT', 'XTZ', 'YFI']
# usdt_pairs = ['AAVE', 'AVAX', 'BCH', 'BTC', 'DOGE', 'ETH', 'LINK', 'LTC', 'SHIB', 'SOL', 'SUSHI', 'UNI', 'YFI']

# pairs = ['BCH/BTC', 'ETH/BTC', 'LINK/BTC', 'LTC/BTC', 'UNI/BTC', 'AAVE/USD', 'ADA/USD', 'ARB/USD', 'AVAX/USD', 'BAT/USD', 'BCH/USD', 'BONK/USD', 'BTC/USD', 'CRV/USD', 'DOGE/USD', 'DOT/USD', 'ETH/USD', 'FIL/USD', 'GRT/USD', 'HYPE/USD', 'LDO/USD', 'LINK/USD', 'LTC/USD', 'ONDO/USD', 'PAXG/USD', 'PEPE/USD', 'POL/USD', 'RENDER/USD', 'SHIB/USD', 'SKY/USD', 'SOL/USD', 'SUSHI/USD', 'TRUMP/USD', 'UNI/USD', 'USDC/USD', 'USDG/USD', 'USDT/USD', 'WIF/USD', 'XRP/USD', 'XTZ/USD', 'YFI/USD', 'AAVE/USDC', 'AVAX/USDC', 'BAT/USDC', 'BCH/USDC', 'BTC/USDC', 'CRV/USDC', 'DOGE/USDC', 'DOT/USDC', 'ETH/USDC', 'GRT/USDC', 'LINK/USDC', 'LTC/USDC', 'SHIB/USDC', 'SOL/USDC', 'SUSHI/USDC', 'UNI/USDC', 'USDT/USDC', 'XTZ/USDC', 'YFI/USDC', 'AAVE/USDT', 'AVAX/USDT', 'BCH/USDT', 'BTC/USDT', 'DOGE/USDT', 'ETH/USDT', 'LINK/USDT', 'LTC/USDT', 'SHIB/USDT', 'SOL/USDT', 'SUSHI/USDT', 'UNI/USDT', 'YFI/USDT']



# 2. Latest bid / ask quote (useful for checking spread before ordering)
quotes = crypto_client.get_crypto_latest_quote(
    CryptoLatestQuoteRequest(symbol_or_symbols=pairs))
print(quotes)


# Add prices to edge list for graph

edges = []


for coin in usd_pairs:
    pair = f'{coin}/USD'
    edges.append(('USD', coin, 1/(quotes[pair].ask_price)))
    edges.append((coin, 'USD', quotes[pair].bid_price))

for coin in usdc_pairs:
    pair = f'{coin}/USDC'
    edges.append(('USDC', coin, 1/(quotes[pair].ask_price)))
    edges.append((coin, 'USDC', quotes[pair].bid_price))

# for coin in btc_pairs:
#     pair = f'{coin}/BTC'
#     edges.append(('BTC', coin, 1/(quotes[pair].ask_price)))
#     edges.append((coin, 'BTC', quotes[pair].bid_price))

# for coin in usdt_pairs:
#     pair = f'{coin}/USDT'
#     edges.append(('USDT', coin, 1/(quotes[pair].ask_price)))
#     edges.append((coin, 'USDT', quotes[pair].bid_price))

exchange_graph = nx.DiGraph()
exchange_graph.add_weighted_edges_from(edges)


overall_greatest_weight = {'weight':float('-inf')}
for node in exchange_graph.nodes:
    for neighbor in exchange_graph.successors(node):
        for path in nx.all_simple_paths(exchange_graph, neighbor, node):
            # print(path)
            path_weight = 1
            path_weight *= exchange_graph[node][neighbor]['weight']

            for i in range(len(path) - 1):
                path_weight *= exchange_graph[path[i]][path[i+1]]['weight']
            # print("path_weight: ", path_weight)

            path.insert(0, node)

            if path_weight > overall_greatest_weight['weight'] and path != ['USDG', 'USD', 'USDG'] and path != ['USD', 'USDG', 'USD'] and path != ['USD', 'USDC', 'USD']:
                    overall_greatest_weight = {'path':path, 'weight':path_weight}


# execute trade if opportunity exists
if overall_greatest_weight['weight'] > 1:
    for i in range(len(overall_greatest_weight['path'])):
        if overall_greatest_weight['path'][i] + '/' + overall_greatest_weight['path'][i+1] in pairs:
            pass

print('Greatest weight factor:', overall_greatest_weight)