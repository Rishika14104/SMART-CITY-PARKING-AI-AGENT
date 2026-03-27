import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

os.makedirs("models", exist_ok=True)

df = pd.read_csv("data/parking_data.csv")

X = df[["hour", "available_slots"]]
y = df["availability"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

joblib.dump(model, "models/parking_model.pkl")

print("Parking model trained and saved!")
