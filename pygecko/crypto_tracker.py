from pycoingecko import CoinGeckoAPI
import pprint

# Create an instance of the CoinGecko API
cg = CoinGeckoAPI()

# Fetch Bitcoin market data for the last 30 days in USD
bitcoin_data = cg.get_coin_market_chart_by_id(id='bitcoin', vs_currency='usd', days=30)

# Print the first 5 price entries
pprint.pprint(bitcoin_data['prices'][:5])