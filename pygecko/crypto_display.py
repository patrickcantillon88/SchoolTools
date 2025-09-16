# 📦 Import necessary libraries
from datetime import datetime
import matplotlib.pyplot as plt

# 📊 Your Bitcoin price data (timestamp in milliseconds, price in USD)
data = [
    [1752365018740, 117413.3981640852],
    [1752368449876, 117379.69191559301],
    [1752372228383, 117599.4768804533],
    [1752375838696, 117668.14079146368],
    [1752379415586, 117791.73467477878]
]

# 🕒 Convert timestamps to datetime objects
timestamps = [point[0] for point in data]
prices = [point[1] for point in data]
dates = [datetime.fromtimestamp(ts / 1000) for ts in timestamps]  # Convert ms to seconds

# 📈 Plot the data
plt.figure(figsize=(10, 5))
plt.plot(dates, prices, marker='o', linestyle='-', color='gold')
plt.title('Bitcoin Price Over Time')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

# 💾 Optional: Save the chart as an image
# plt.savefig('bitcoin_price_chart.png')

# 🚀 Show the chart
plt.show()