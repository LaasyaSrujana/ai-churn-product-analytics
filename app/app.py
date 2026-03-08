import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load trained model
model = joblib.load("../models/churn_model.pkl")

st.set_page_config(page_title="AI Churn Prediction System", layout="centered")

st.title(" AI-Enabled Churn Prediction System")

# Create Tabs
tab1, tab2 = st.tabs(["Prediction Tool", "Analytics Dashboard"])

# -----------------------------
# TAB 1 : PREDICTION TOOL
# -----------------------------
with tab1:

    st.subheader("Predict User Churn Risk")

    total_orders = st.number_input("Total Orders", min_value=0, value=2)
    avg_order_value = st.number_input("Average Order Value (₹)", value=500.0)
    avg_discount = st.number_input("Average Discount Used (₹)", value=100.0)
    avg_delivery_time = st.number_input("Average Delivery Time (mins)", value=35.0)

    if st.button("Predict Churn Risk"):

        input_data = np.array([[total_orders, avg_order_value, avg_discount, avg_delivery_time]])

        probability = model.predict_proba(input_data)[0][1]

        if probability > 0.7:
            risk = "High Risk "
            recommendation = "Offer strong discount + push notification"
        elif probability > 0.4:
            risk = "Medium Risk "
            recommendation = "Send reminder + small incentive"
        else:
            risk = "Low Risk "
            recommendation = "No aggressive retention needed"

        st.subheader("Prediction Result")

        st.write("Churn Probability:", round(probability * 100, 2), "%")
        st.write("Risk Segment:", risk)

        st.subheader("Recommended Action")
        st.write(recommendation)

        revenue_at_risk = probability * 800

        st.subheader("Estimated Revenue At Risk")
        st.write("₹", round(revenue_at_risk, 2))


# -----------------------------
# TAB 2 : ANALYTICS DASHBOARD
# -----------------------------
with tab2:

    st.subheader("Churn Analytics Overview")

    total_users = 20000
    churned_users = 1906
    churn_rate = (churned_users / total_users) * 100

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Users", total_users)
    col2.metric("Churned Users", churned_users)
    col3.metric("Churn Rate %", round(churn_rate, 2))

    st.subheader("Feature Importance")

    data = {
        "feature": [
            "total_orders",
            "avg_order_value",
            "avg_discount",
            "avg_delivery_time"
        ],
        "importance": [
            0.324788,
            0.258884,
            0.248898,
            0.167430
        ]
    }

    df = pd.DataFrame(data)

    st.bar_chart(df.set_index("feature"))