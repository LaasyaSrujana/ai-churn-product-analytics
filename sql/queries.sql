-- ===============================
-- CHURN RATE CALCULATION
-- ===============================

WITH last_orders AS (
SELECT 
    user_id,
    MAX(order_time) AS last_order_date
FROM orders
GROUP BY user_id
)

SELECT
COUNT(*) FILTER (
WHERE CURRENT_DATE - last_order_date::date > 30
) AS churned_users,

COUNT(*) AS total_users,

ROUND(
COUNT(*) FILTER (
WHERE CURRENT_DATE - last_order_date::date > 30
) * 100.0 / COUNT(*),2
) AS churn_rate_percent

FROM last_orders;



-- ===============================
-- CHURN BY ORDER FREQUENCY
-- ===============================

SELECT
total_orders,
COUNT(*) FILTER (WHERE churn_flag = 1) AS churned_users,
COUNT(*) AS total_users,

ROUND(
COUNT(*) FILTER (WHERE churn_flag = 1) * 100.0 / COUNT(*),2
) AS churn_rate_percent

FROM user_features

GROUP BY total_orders
ORDER BY total_orders;



-- ===============================
-- CHURN BY CITY
-- ===============================

SELECT
city,

COUNT(*) FILTER (WHERE churn_flag = 1) AS churned_users,

COUNT(*) AS total_users,

ROUND(
COUNT(*) FILTER (WHERE churn_flag = 1) * 100.0 / COUNT(*),2
) AS churn_rate_percent

FROM users

GROUP BY city
ORDER BY churn_rate_percent DESC;