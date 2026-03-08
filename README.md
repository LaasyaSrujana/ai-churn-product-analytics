# AI-Enabled Churn Prediction & Retention Optimization

## Project Overview

Customer churn is a major revenue risk for food delivery platforms such as **Swiggy, Zomato, and Uber Eats**. Retaining existing users is significantly cheaper than acquiring new ones.

This project builds an **end-to-end product analytics system** that:

* Predicts user churn risk using machine learning
* Segments users into risk groups
* Estimates business impact of churn
* Simulates retention campaigns using A/B testing
* Deploys an interactive analytics tool with Streamlit

The goal is to demonstrate **how product analytics teams detect churn, design interventions, and evaluate ROI.**

---

# Business Problem

Food delivery platforms experience churn when users stop ordering.
Product teams need to answer:

* Which users are most likely to churn?
* What behavioral signals indicate churn?
* What retention campaigns should be deployed?
* Will retention campaigns generate positive ROI?

This project answers those questions through **data analysis, machine learning, and experimentation.**

---

# Tech Stack

Python
PostgreSQL
SQL
Scikit-learn
Streamlit
Pandas / NumPy

---

# Dataset Simulation

A synthetic dataset was generated to simulate a real food delivery platform environment.

Dataset characteristics:

* 20,000 users
* 10,000+ orders
* order value
* delivery time
* discount usage
* user behavior metrics

This allows realistic churn modeling without real company data.

---

# Product Analytics with SQL

Key analyses were performed using SQL:

### Churn Rate Calculation

Determining the percentage of users who stopped ordering.

### Churn by Order Frequency

Identifying how user engagement correlates with churn.

### Churn by City

Detecting geographic churn patterns.

SQL queries used in the project are stored in:

```
sql/queries.sql
```

---

# Feature Engineering

User behavioral features were created to train the churn model:

* total_orders
* avg_order_value
* avg_discount
* avg_delivery_time

These features represent **engagement, spending behavior, and service experience**.

---

# Machine Learning Model

Algorithm used:

**Random Forest Classifier**

Model Performance:

ROC-AUC Score: **0.92**

Feature Importance:

1. total_orders
2. avg_order_value
3. avg_discount
4. avg_delivery_time

This indicates **order frequency is the strongest churn predictor.**

---

# Risk Segmentation

Users are classified into:

Low Risk
Medium Risk
High Risk

This enables product teams to **target retention campaigns more efficiently instead of sending discounts to all users.**

---

# Business Impact Simulation

Churn predictions were used to estimate financial impact.

Example simulation results:

Revenue at Risk: ₹296,800
Estimated Revenue Saved: ₹74,400
Campaign Cost: ₹41,760

Net Gain: **₹32,640**

This demonstrates that **targeted retention campaigns can generate positive ROI.**

---

# Retention Experiment Simulation (A/B Testing)

Product teams often validate retention strategies using experiments.

A simulated A/B test was conducted:

Control Group: No intervention
Treatment Group: Discount campaign

Experiment Results:

Control Churn Rate: 10.22%
Treatment Churn Rate: 6.53%
Churn Reduction: **3.69%**

Business Impact:

Revenue Saved: ₹73,863
Campaign Cost: ₹300,000

Net Impact: Negative ROI

Insight:

The experiment shows that **not all retention campaigns are profitable**, highlighting the importance of experimentation before scaling.

---

# Deployment

A **Streamlit application** was built to operationalize the model.

The app includes:

Prediction Tool
Analytics Dashboard
Risk Segmentation
Revenue Impact Estimation

Run the app using:

```
python -m streamlit run app.py
```

---

# Project Structure

```
ai-churn-product-analytics
│
├── app
│   └── app.py
│
├── models
│   └── churn_model.pkl
│
├── sql
│   └── queries.sql
│
├── reports
│   └── insights.md
│
├── generate_data.py
├── train_model.py
├── retention_experiment.py
└── README.md
```

---

# Key Product Insights

* Users with **only one order show the highest churn risk.**
* **Delivery delays increase churn probability.**
* **Heavy discount dependency correlates with churn.**
* Targeting only high-risk users improves retention efficiency.
* A/B testing is essential before scaling retention campaigns.

---

# Future Improvements

Add recency features such as **days_since_last_order**

Implement **real-time churn monitoring dashboards**

Integrate **A/B testing frameworks for retention experiments**

Connect to **live data pipelines instead of synthetic datasets**

---

# Conclusion

This project demonstrates how product analytics teams combine:

* SQL analysis
* behavioral feature engineering
* machine learning
* experimentation
* business impact modeling

to design effective churn reduction strategies.

The result is a **production-style churn analytics system similar to those used in large consumer platforms.**
