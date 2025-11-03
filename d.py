# Smart Dustbin with Cloud Monitoring System
# Author: Swetha S (MCA - Data Analyst)

import time
import requests
import random

# ================================================================
#                ThingSpeak Cloud Configuration
# ================================================================
THINGSPEAK_API_KEY = "YOUR_API_KEY"   # 🔴 Replace with your ThingSpeak Write API Key
THINGSPEAK_URL = "https://api.thingspeak.com/update"


MAX_HEIGHT = 30.0   # cm - Height of the dustbin
UPDATE_INTERVAL = 15  # seconds (ThingSpeak requires >=15 sec between updates)


def get_distance():
    """Simulate ultrasonic sensor reading (distance in cm)."""
    distance = random.uniform(5, 30)  # random value between 5 and 30 cm
    return round(distance, 2)

def send_to_cloud(level):
    """Send dustbin fill level to ThingSpeak cloud."""
    try:
        params = {
            'api_key': THINGSPEAK_API_KEY,
            'field1': level
        }
        # ✅ Use POST instead of GET (avoids HTTP 400 error)
        response = requests.post(THINGSPEAK_URL, params)
        
        if response.status_code == 200 and response.text.strip() != "0":
            print(f"✅ Data sent successfully! Bin Level: {level}%")
        elif response.text.strip() == "0":
            print("⚠️ Data rejected — check API key or field settings.")
        else:
            print(f"❌ Failed to send data. HTTP {response.status_code}: {response.text}")
    except Exception as e:
        print("⚠️ Error while sending data:", e)


def main():
    print("\n🗑️ Smart Dustbin with Cloud Monitoring System (Simulation Mode)\n")
    print("System started... sending data to ThingSpeak every 15 seconds.\n")
    print("---------------------------------------------------------------")

    while True:
        # Simulate sensor distance
        distance = get_distance()
        print(f"Measured Distance: {distance} cm")

        # Calculate fill level (%)
        if distance < 0:
            distance = 0
        elif distance > MAX_HEIGHT:
            distance = MAX_HEIGHT

        fill_level = ((MAX_HEIGHT - distance) / MAX_HEIGHT) * 100
        fill_level = round(fill_level, 2)

        print(f"Bin Fill Level: {fill_level}%")

        # Send data to ThingSpeak
        send_to_cloud(fill_level)

        # Local alert
        if fill_level >= 90:
            print("⚠️ ALERT: Dustbin is almost full!\n")

        print("---------------------------------------------------------------")
        time.sleep(UPDATE_INTERVAL)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
