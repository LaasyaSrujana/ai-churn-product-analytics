import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from faker import Faker
import random
from datetime import datetime, timedelta

# Database connection
engine = create_engine("postgresql://postgres:suji2006@localhost:5432/churn_db")

fake = Faker()

# Generate users
num_users = 10000

users_data = []

for i in range(num_users):
    signup_date = datetime.now() - timedelta(days=random.randint(0, 180))
    
    users_data.append({
        "signup_date": signup_date,
        "city": random.choice(["Mumbai", "Delhi", "Bangalore", "Hyderabad"]),
        "acquisition_channel": random.choice(["Google Ads", "Instagram", "Referral", "Organic"]),
        "is_subscribed": random.choice([True, False])
    })

users_df = pd.DataFrame(users_data)

# Insert into PostgreSQL
users_df.to_sql("users", engine, if_exists="append", index=False)

print("Users inserted successfully.")
# Generate orders
orders_data = []

user_ids = pd.read_sql("SELECT user_id FROM users", engine)["user_id"].tolist()

for user_id in user_ids:
    
    behavior_type = random.choices(
        ["active", "moderate", "churned"],
        weights=[0.5, 0.3, 0.2]
    )[0]
    
    if behavior_type == "active":
        num_orders = random.randint(5, 15)
        max_days_ago = 10
        
    elif behavior_type == "moderate":
        num_orders = random.randint(2, 6)
        max_days_ago = 30
        
    else:  # churned
        num_orders = random.randint(1, 3)
        max_days_ago = 90

    for _ in range(num_orders):
        order_time = datetime.now() - timedelta(days=random.randint(0, max_days_ago))
        
        orders_data.append({
            "user_id": user_id,
            "order_time": order_time,
            "order_value": round(random.uniform(200, 1200), 2),
            "discount_amount": round(random.uniform(0, 200), 2),
            "delivery_time_mins": random.randint(20, 60),
            "status": random.choice(["placed", "delivered", "cancelled"])
        })

orders_df = pd.DataFrame(orders_data)

orders_df.to_sql("orders", engine, if_exists="append", index=False)

print("Orders inserted successfully.")