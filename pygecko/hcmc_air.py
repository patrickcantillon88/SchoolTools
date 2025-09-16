import requests
import json
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from datetime import datetime

# Your WAQI API token
API_TOKEN = "3f869902c044ec3d5c016542d69ba5c12e94dd92"

# Thu Duc station near Thảo Điền
url = f'https://api.waqi.info/feed/@878/?token={API_TOKEN}'

# Data storage
timestamps = []
aqi_values = []

# Fetch AQI from the API
def get_aqi():
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print(json.dumps(data, indent=2))  # Debug: show full response

        aqi = data['data']['aqi']

        if aqi == '-' or aqi is None:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Invalid AQI value received: {aqi}")
            return None, None

        timestamp = datetime.now()
        print(f"[{timestamp.strftime('%H:%M:%S')}] AQI: {aqi}")
        return timestamp, float(aqi)

    except Exception as e:
        print(f"Error fetching AQI: {e}")
        return None, None

# Update function for animation
def update(frame):
    timestamp, aqi = get_aqi()
    if timestamp and aqi:
        timestamps.append(timestamp)
        aqi_values.append(aqi)
        ax.clear()
        ax.plot(timestamps, aqi_values, marker='o', linestyle='-', color='green')
        ax.set_title("Real-Time AQI in Ho Chi Minh City (Thu Duc)")
        ax.set_xlabel("Time")
        ax.set_ylabel("AQI")
        ax.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()

# Set up plot
fig, ax = plt.subplots()
ani = animation.FuncAnimation(fig, update, interval=60000, cache_frame_data=False)  # Update every 60 seconds

plt.show()