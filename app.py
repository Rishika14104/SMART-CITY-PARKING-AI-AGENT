import streamlit as st
from agent import smart_agent

st.title("🚦 SmartCity Traffic & Parking AI Agent")

locations = ["A","B","C","D","E"]

source = st.selectbox("Select Source", locations)
destination = st.selectbox("Select Destination", locations)

if st.button("Find Best Route"):

    if source == destination:
        st.error("Source and Destination cannot be same")
    
    else:
        result = smart_agent(source, destination)

        st.subheader("AI Decision")

        st.write("Suggested Route:", result["route"])
        st.write("Total Distance:", result["distance"],"km")
        st.write("Predicted Congestion Level:", result["predicted_congestion"])
        st.write("Parking Available:", result["parking_available"])