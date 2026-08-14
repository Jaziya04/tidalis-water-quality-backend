import time
import random
import requests

# Your local Django REST API Endpoint
API_URL = "http://127.0.0.1:8000/api/readings/"
DEVICE_ID = "esp32-ocean-node-01"

print("🌊 Starting ESP32 Ocean Node Simulation...")
print("Press Ctrl+C to stop.\n")

while True:
    # 1. Simulate sensor readings within realistic marine parameters
    sensor_data = {
        "device_id": DEVICE_ID,
        "temperature": round(random.uniform(22.0, 31.0), 2),  # °C
        "turbidity": round(random.uniform(0.5, 5.0), 2),     # NTU
        "ph": round(random.uniform(6.5, 8.5), 2)             # pH scale
    }

    try:
        # 2. Send the HTTP POST request to Django
        response = requests.post(API_URL, json=sensor_data)
        
        if response.status_code == 201:
            print(f"✅ [SUCCESS] Sent: {sensor_data}")
        else:
            print(f"❌ [FAILED] Status Code: {response.status_code} | {response.text}")

    except requests.exceptions.ConnectionError:
        print("⚠️ [ERROR] Could not connect to Django server. Is 'python manage.py runserver' running?")

    # 3. Wait 5 seconds before sending the next reading
    time.sleep(5)