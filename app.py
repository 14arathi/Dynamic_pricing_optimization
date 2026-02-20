# ============================================
# Streamlit Price Prediction App (USD → INR)
# ============================================
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load the trained model
model = joblib.load("data/boutique_pricing_model.pkl")

st.title("📦 Boutique Price Prediction")

# User Inputs
# ============================================
with st.form("product_form"):
    category = st.selectbox("Category", ["Outerwear", "Tops", "Accessories", "Shoes", "Bottoms", "Dresses"])

    brand = st.selectbox("Brand", ["Zara", "Uniqlo", "Banana Republic", "Mango", "H&M", "Ann Taylor", "Gap", "Forever21"])

    season = st.selectbox("Season", ["Spring", "Summer", "Autumn", "Winter"])

    size = st.selectbox("Size", ["S", "M", "L", "XL", "NaN"])

    color = st.selectbox("Color", ["Red", "Pink", "Black", "White", "Blue", "Green"])

    original_price = st.number_input("Original Price (USD)", min_value=0.0, value=100.0, step=1.0)

    markdown_percentage = st.number_input("Markdown %", min_value=0.0, max_value=100.0, value=0.0, step=0.1)

    stock_quantity = st.number_input("Stock Quantity", min_value=0, value=10, step=1)

    customer_rating = st.number_input("Customer Rating", min_value=0.0, max_value=5.0, value=3.0, step=0.1)

    month = st.number_input("Purchase Month (1-12)", min_value=1, max_value=12, value=7, step=1)
    
    quarter = ((month-1)//3) + 1

    submitted = st.form_submit_button("Predict Price")





# Prediction Logic
# ============================================



if submitted:
    # Create a single-row dataframe
    input_dict = {
        "original_price": [original_price],
        "markdown_percentage": [markdown_percentage],
        "stock_quantity": [stock_quantity],
        "customer_rating": [customer_rating],
        "month": [month],
        "quarter": [quarter],
        "demand_growth": [0]  # default 0 for new input
    }
    
    input_df = pd.DataFrame(input_dict)

    # Add categorical columns
    cat_cols = {
        "category": category,
        "brand": brand,
        "season": season,
        "size": size,
        "color": color
    }
    
    for col, val in cat_cols.items():

        dummy_col = f"{col}_{val}"

        input_df[dummy_col] = 1
    
    # Ensure all training features exist

    trained_cols = model.feature_names_in_

    for col in trained_cols:

        if col not in input_df.columns:

            input_df[col] = 0
    
    # Reorder columns

    input_df = input_df[trained_cols]

    # Predict

    predicted_price_usd = model.predict(input_df)[0]

    # Convert to INR

    usd_to_inr = 83  # fixed conversion rate
    
    predicted_price_inr = predicted_price_usd * usd_to_inr

    st.success(f"Predicted Price: ${predicted_price_usd:.2f} (≈ ₹{predicted_price_inr:.2f})")