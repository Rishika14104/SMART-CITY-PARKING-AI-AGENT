import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

os.makedirs("models", exist_ok=True)

df = pd.read_csv("data/traffic_data.csv")

X = df[["hour", "vehicle_count", "speed"]]
y = df["congestion_level"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor()
model.fit(X_train, y_train)

joblib.dump(model, "models/traffic_model.pkl")

print("Traffic model trained and saved!")
