import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
import joblib

# Database connection
engine = create_engine("postgresql://postgres:suji2006@localhost:5432/churn_db")

# Load data
df = pd.read_sql("SELECT * FROM user_features", engine)

# Drop user_id
df = df.drop(columns=["user_id", "last_order"])

# Handle missing values (if any)
df = df.fillna(0)

# Features & target
X = df.drop("churn_flag", axis=1)
y = df["churn_flag"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predictions
y_proba = model.predict_proba(X_test)[:, 1]

# Change threshold from 0.5 to 0.3
y_pred = (y_proba > 0.3).astype(int)

# Evaluation
print("ROC-AUC Score:", roc_auc_score(y_test, y_proba))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

risk_segment = pd.cut(
    y_proba,
    bins=[0, 0.4, 0.7, 1],
    labels=["Low", "Medium", "High"]
)

risk_df = pd.DataFrame({
    "actual": y_test.values,
    "probability": y_proba,
    "risk_segment": risk_segment
})

print("\nRisk Segment Distribution:\n")
print(risk_df["risk_segment"].value_counts())
# 🔥 BUSINESS IMPACT SIMULATION

avg_monthly_revenue = 800
retention_cost = 120

high_risk_users = (risk_df["risk_segment"] == "High").sum()
medium_risk_users = (risk_df["risk_segment"] == "Medium").sum()

# Revenue at risk (only churn class users in test set)
revenue_at_risk = risk_df[risk_df["actual"] == 1].shape[0] * avg_monthly_revenue

# Expected recoveries
expected_high_recovery = high_risk_users * 0.40
expected_medium_recovery = medium_risk_users * 0.20

# Revenue saved
revenue_saved = (
    expected_high_recovery + expected_medium_recovery
) * avg_monthly_revenue

# Campaign cost
campaign_cost = (high_risk_users + medium_risk_users) * retention_cost

# Net impact
net_gain = revenue_saved - campaign_cost

print("\n===== BUSINESS IMPACT ESTIMATION =====")
print("High Risk Users:", high_risk_users)
print("Medium Risk Users:", medium_risk_users)
print("Revenue At Risk (₹):", revenue_at_risk)
print("Estimated Revenue Saved (₹):", int(revenue_saved))
print("Campaign Cost (₹):", campaign_cost)
print("Net Gain (₹):", int(net_gain))
# Save model
joblib.dump(model, "models/churn_model.pkl")

print("Model saved successfully.")
# Feature importance
importances = pd.DataFrame({
    "feature": X.columns,
    "importance": model.feature_importances_
}).sort_values(by="importance", ascending=False)

print("\nFeature Importance:\n")
print(importances)