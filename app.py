import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("competitor.pkl")

st.title("Competitor Price Prediction")
st.write("Prediction")

# Inputs
store_id = st.selectbox("Store_ID", ['S001', 'S002', 'S003', 'S004', 'S005'])
product_id = st.selectbox("Product_ID",['P0001', 'P0002', 'P0003', 'P0004', 'P0005', 'P0006', 'P0007','P0008','P0009', 'P0010', 'P0011', 'P0012', 'P0013', 'P0014', 'P0015', 'P0016','P0017', 'P0018', 'P0019', 'P0020'])
category = st.selectbox("Category", ['Furniture', 'Groceries', 'Clothing', 'Electronics', 'Toys'])
region = st.selectbox("Region", ['West', 'North', 'South', 'East'])
inventory_level = st.number_input("Inventory_Level", min_value=0)
units_ordered = st.number_input("Units_Ordered", min_value=0)
discount = st.number_input("Discount", min_value=0.0)
weather_condition = st.selectbox("Weather_Condition", ['Cloudy', 'Rainy', 'Sunny', 'Snowy'])
promotion = st.selectbox("Promotion", [0, 1])
seasonality = st.selectbox("Seasonality", ['Spring', 'Summer', 'Autumn', 'Winter'])
epidemic = st.selectbox("Epidemic", [0, 1])
demand = st.number_input("Demand", min_value=0)

# Create DataFrame (1 row)
frame = pd.DataFrame([{
    'Store_ID': store_id,
    'Product_ID': product_id,
    'Category': category,
    'Region': region,
    'Inventory_Level': inventory_level,
    'Units_Ordered': units_ordered,
    'Discount': discount,
    'Weather_Condition': weather_condition,
    'Promotion': promotion,
    'Seasonality': seasonality,
    'Epidemic': epidemic,
    'Demand': demand
}])

# Prediction
if st.button("Predict"):
    prediction = model.predict(frame)[0]
    st.success(f"Predicted  Competitor Price: {prediction}")
