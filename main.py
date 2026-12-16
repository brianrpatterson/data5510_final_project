import os
from alpaca.data.historical import CryptoHistoricalDataClient
from alpaca.data.requests import CryptoLatestQuoteRequest
from alpaca.trading.client import TradingClient
from alpaca.trading.enums import OrderSide, TimeInForce
from alpaca.trading.requests import LimitOrderRequest, MarketOrderRequest
from alpaca.common.exceptions import APIError
import networkx as nx
from itertools import permutations
import datetime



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



input('pause')

crypto_client = CryptoHistoricalDataClient(API_KEY, SECRET_KEY)


usd_pairs = ['USDC', 'USDG', 'USDT', 'ETH', 'SOL']
usdc_pairs = ['AAVE', 'AVAX', 'BAT', 'BCH', 'BTC', 'CRV', 'DOGE', 'DOT', 'ETH', 'GRT', 'LINK', 'LTC', 'SHIB', 'SOL', 'SUSHI', 'UNI', 'USDT', 'XTZ', 'YFI']
btc_pairs = ['BCH', 'ETH', 'LINK', 'LTC', 'UNI']


pairs = ['USDC/USD', 'USDG/USD', 'USDT/USD', 'AAVE/USDC', 'AVAX/USDC', 'BAT/USDC', 'BCH/USDC', 'BTC/USDC', 'CRV/USDC', 'DOGE/USDC', 'DOT/USDC', 'ETH/USDC', 'GRT/USDC', 'LINK/USDC', 'LTC/USDC', 'SHIB/USDC', 'SOL/USDC', 'SUSHI/USDC', 'UNI/USDC', 'USDT/USDC', 'XTZ/USDC', 'YFI/USDC', 'BTC/USD', 'ETH/USD', 'SOL/USD', 'BCH/BTC', 'ETH/BTC', 'LINK/BTC', 'LTC/BTC', 'UNI/BTC']




# 2. Latest bid / ask quote (useful for checking spread before ordering)
quotes = crypto_client.get_crypto_latest_quote(
    CryptoLatestQuoteRequest(symbol_or_symbols=pairs))
# print(quotes)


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

for coin in btc_pairs:
    pair = f'{coin}/BTC'
    edges.append(('BTC', coin, 1/(quotes[pair].ask_price)))
    edges.append((coin, 'BTC', quotes[pair].bid_price))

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

print('Greatest weight factor:', overall_greatest_weight)


# execute trade if opportunity exists

# note: for demonstration purposes a trigger weight of 0.99 is used. This will lead to monetary loss but I wasn't able to ever get over 1 using alpaca
# I believe this is due in large part to the base/quote model on alpaca heavily restricting the number of viable trades
if overall_greatest_weight['weight'] > 0.99:
    for i in range(len(overall_greatest_weight['path'])-1):
        if overall_greatest_weight['path'][i] + '/' + overall_greatest_weight['path'][i+1] in pairs:
            symbol = overall_greatest_weight['path'][i] + '/' + overall_greatest_weight['path'][i+1]
            symbol_noslash = overall_greatest_weight['path'][i] + overall_greatest_weight['path'][i+1]

            # in theory we should use this to avoid errors but I haven't enough time
            try:
                pos = trading_client.get_open_position(symbol_noslash)
                qty = float(pos.qty_available)
            except APIError:
                qty = 0.0
            market_buy = MarketOrderRequest(
            symbol=symbol,
            notional=10.0,
            side=OrderSide.SELL,
            time_in_force=TimeInForce.IOC,)
            order = trading_client.submit_order(order_data=market_buy)
            print("Submitted order ID:", order.id)

        elif overall_greatest_weight['path'][i+1] + '/' + overall_greatest_weight['path'][i] in pairs:
            symbol = overall_greatest_weight['path'][i+1] + '/' + overall_greatest_weight['path'][i]
            symbol_noslash = overall_greatest_weight['path'][i+1] + overall_greatest_weight['path'][i]

            # see above
            try:
                pos = trading_client.get_open_position(symbol_noslash)
                qty = float(pos.qty_available)
            except APIError:
                qty = 0.0

            
            market_buy = MarketOrderRequest(
            symbol=symbol,
            notional=10.0,
            side=OrderSide.BUY,
            time_in_force=TimeInForce.IOC,)
            order = trading_client.submit_order(order_data=market_buy)
            print("Submitted order ID:", order.id)
        else:
            print('Something broken')



# create csv file to store currency pairs

local_now = datetime.datetime.now().strftime("%Y.%m.%d:%H.%M")
file = open(f'/home/ubuntu/data5510_final_project/data/currency_pair_{local_now}.txt','w')

for edge in edges:
    file.write(f'{edge[0]},{edge[1]},{edge[2]}\n')
file.close()