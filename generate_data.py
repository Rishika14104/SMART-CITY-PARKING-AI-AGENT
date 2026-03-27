import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

os.makedirs("data", exist_ok=True)

# Generate traffic data
records = []
start_time = datetime(2025, 1, 1)

for i in range(1000):
    timestamp = start_time + timedelta(hours=i)
    hour = timestamp.hour
    
    # Simulate congestion
    if 8 <= hour <= 10 or 17 <= hour <= 19:
        congestion = random.randint(70, 100)
    else:
        congestion = random.randint(20, 60)
        
    vehicle_count = congestion + random.randint(-10, 10)
    speed = 100 - congestion
    
    records.append([timestamp, hour, vehicle_count, speed, congestion])

traffic_df = pd.DataFrame(records, 
    columns=["timestamp", "hour", "vehicle_count", "speed", "congestion_level"])

traffic_df.to_csv("data/traffic_data.csv", index=False)


# Generate parking data
records = []

for i in range(1000):
    timestamp = start_time + timedelta(hours=i)
    hour = timestamp.hour
    
    total_slots = 100
    
    if 8 <= hour <= 10 or 17 <= hour <= 19:
        available_slots = random.randint(5, 30)
    else:
        available_slots = random.randint(40, 90)
        
    records.append([timestamp, hour, total_slots, available_slots])

parking_df = pd.DataFrame(records, 
    columns=["timestamp", "hour", "total_slots", "available_slots"])

parking_df["availability"] = parking_df["available_slots"].apply(lambda x: 1 if x > 20 else 0)

parking_df.to_csv("data/parking_data.csv", index=False)

print("Datasets Generated Successfully!")
