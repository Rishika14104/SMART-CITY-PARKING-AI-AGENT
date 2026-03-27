import joblib
import datetime
import os
from route_optimizer import find_best_route

# Get project base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load models safely
traffic_model = joblib.load(os.path.join(BASE_DIR,"models/traffic_model.pkl"))
parking_model = joblib.load(os.path.join(BASE_DIR,"models/parking_model.pkl"))

def smart_agent(source, destination):

    current_hour = datetime.datetime.now().hour

    # Sample inputs (can be replaced with real data)
    traffic_density = 60
    weather_score = 40
    parking_slots = 50

    congestion_prediction = traffic_model.predict([[current_hour, traffic_density, weather_score]])[0]

    parking_prediction = parking_model.predict([[current_hour, parking_slots]])[0]

    route, distance = find_best_route(source, destination)

    decision = {
        "route": route,
        "distance": distance,
        "predicted_congestion": round(float(congestion_prediction), 2),
        "parking_available": "Yes" if parking_prediction == 1 else "No"
    }

    return decision