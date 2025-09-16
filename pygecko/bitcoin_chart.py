# 📦 Import libraries
import requests
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from datetime import datetime

# 🧱 Initialize empty DataFrame
df = pd.DataFrame(columns=['date', 'price'])

# 🎯 Function to fetch live Bitcoin price from CoinGecko
def get_live_price():
    url = 'https://api.coingecko.com/api/v3/simple/price'
    params = {
        'ids': 'bitcoin',
        'vs_currencies': 'usd'
    }
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        price = data['bitcoin']['usd']
        timestamp = datetime.now()
        return timestamp, price
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None, None

# 📈 Set up the plot
fig, ax = plt.subplots(figsize=(10, 5))
line, = ax.plot([], [], color='gold', marker='o')
ax.set_title('Live Bitcoin Price')
ax.set_xlabel('Time')
ax.set_ylabel('Price (USD)')
ax.grid(True)

# 🔄 Update function for animation
def update(frame):
    global df
    timestamp, price = get_live_price()
    if timestamp and price:
        new_data = pd.DataFrame([[timestamp, price]], columns=['date', 'price'])
        df = pd.concat([df, new_data], ignore_index=True)

        # Keep only the last 20 data points
        df = df.tail(20)

        line.set_data(df['date'], df['price'])
        ax.relim()
        ax.autoscale_view()
        plt.xticks(rotation=45)
    return line,

# 🚀 Animate the chart (updates every 5 seconds)
ani = animation.FuncAnimation(fig, update, interval=5000)
plt.tight_layout()
plt.show()