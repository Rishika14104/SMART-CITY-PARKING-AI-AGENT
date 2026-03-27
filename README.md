# 🚦 SmartCity Traffic & Parking AI Agent

## Project Overview
The SmartCity AI Agent is an intelligent system designed to improve urban transportation by predicting traffic congestion and parking availability while suggesting the best route between locations.

This project combines **Machine Learning, Graph Algorithms, and Streamlit UI** to simulate a smart city traffic decision system.

---

## Objectives
- Predict traffic congestion using ML models
- Predict parking availability
- Suggest shortest route using graph optimization
- Build an AI decision agent
- Provide an interactive UI using Streamlit

---

## Technologies Used

### Programming Language:
- Python

### Libraries:
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- NetworkX
- Joblib

### Concepts Used:
- Machine Learning
- AI Agents
- Route Optimization
- Graph Theory
- Data Prediction

---

## Project Structure

SMARTCITY-AI-AGENT
│── app.py
│── agent.py
│── route_optimizer.py
│── generate_data.py
│── train_traffic_model.py
│── train_parking_model.py
│── requirements.txt
│
├── data
│ ├── traffic_data.csv
│ ├── parking_data.csv
│
├── models
│ ├── traffic_model.pkl
│ ├── parking_model.pkl


---

## ⚙️ Installation Steps

### Step 1: Clone repository

git clone https://github.com/Rishika14104/SMART-CITY-PARKING-AI-AGENT.git


### Step 2: Go to project folder

cd SmartCity-AI-Agent


### Step 3: Install requirements

pip install -r requirements.txt


### Step 4: Run project

streamlit run app.py


---

##  How it Works

### Step 1:
System takes source and destination.

### Step 2:
Traffic ML model predicts congestion based on:
- Current time
- Traffic density
- Weather factor

### Step 3:
Parking model predicts parking availability.

### Step 4:
Route optimizer finds shortest path using graph algorithm.

### Step 5:
AI Agent combines all predictions and makes decision.

---

##  Features

✔ Traffic prediction  
✔ Parking prediction  
✔ Route optimization  
✔ AI decision making  
✔ Interactive UI  
✔ Modular design  

---

##  Advantages

- Reduces traffic congestion
- Saves travel time
- Helps smart city planning
- AI based decision making
- Scalable architecture

---

##  Limitations

- Uses simulated data
- Limited locations
- No real-time API integration
- Basic ML models

---

##  Future Enhancements

- Google Maps API integration
- Real-time traffic data
- IoT sensor integration
- Deep Learning models
- Mobile application
- Live parking tracking

---

##  Output Screenshots

<img width="1920" height="1020" alt="Image" src="https://github.com/user-attachments/assets/cdc50b03-2390-44ca-9ab7-b6cf6ed8ea27" />

<img width="1920" height="1020" alt="Image" src="https://github.com/user-attachments/assets/0afc9c2d-e81f-4259-81fd-1e38eb3f83fc" />


##  Author

**Name:** Kosireddy Rishika  
**Project:** SmartCity AI Agent  
**Domain:** Artificial Intelligence / Machine Learning  


##  Conclusion

This project demonstrates how AI can be used in Smart City infrastructure to improve transportation efficiency and decision making using Machine Learning and optimization algorithms.


