import numpy as np
import pandas as pd

np.random.seed(42)

# Simulated users
n_users = 5000

data = pd.DataFrame({
    "user_id": range(1, n_users + 1),
    "group": np.random.choice(["control", "treatment"], size=n_users)
})

# Base churn probability
base_churn_rate = 0.10

# Treatment reduces churn by 25%
treatment_churn_rate = base_churn_rate * 0.75

data["churn"] = np.where(
    data["group"] == "control",
    np.random.binomial(1, base_churn_rate, n_users),
    np.random.binomial(1, treatment_churn_rate, n_users)
)

# Calculate churn rates
results = data.groupby("group")["churn"].mean()

control_churn = results["control"]
treatment_churn = results["treatment"]

uplift = control_churn - treatment_churn

print("\n===== A/B TEST RESULTS =====")

print("Control Churn Rate:", round(control_churn * 100,2), "%")
print("Treatment Churn Rate:", round(treatment_churn * 100,2), "%")
print("Churn Reduction:", round(uplift * 100,2), "%")

# Revenue impact simulation
avg_monthly_revenue = 800
campaign_cost = 120

users_targeted = n_users / 2

revenue_saved = uplift * users_targeted * avg_monthly_revenue
total_cost = users_targeted * campaign_cost

net_gain = revenue_saved - total_cost

print("\n===== BUSINESS IMPACT =====")

print("Revenue Saved (₹):", int(revenue_saved))
print("Campaign Cost (₹):", int(total_cost))
print("Net Gain (₹):", int(net_gain))