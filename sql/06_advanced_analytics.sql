USE telecomx;

-- Rank contract types by churn rate.
WITH contract_stats AS (
    SELECT contract_type,
           COUNT(*) AS customers,
           AVG(churn_status = 'Yes') AS churn_rate
    FROM subscriptions
    GROUP BY contract_type
)
SELECT contract_type, customers,
       ROUND(100 * churn_rate, 2) AS churn_rate_pct,
       RANK() OVER (ORDER BY churn_rate DESC) AS churn_rank
FROM contract_stats;

-- Rank high-risk payment methods.
WITH payment_stats AS (
    SELECT payment_method,
           COUNT(*) AS customers,
           AVG(churn_status = 'Yes') AS churn_rate
    FROM subscriptions
    GROUP BY payment_method
)
SELECT payment_method, customers,
       ROUND(100 * churn_rate, 2) AS churn_rate_pct,
       DENSE_RANK() OVER (ORDER BY churn_rate DESC) AS churn_rank
FROM payment_stats;

-- Running monthly revenue ordered by tenure for retained customers.
WITH retained AS (
    SELECT customer_id, tenure, monthly_charges,
           SUM(monthly_charges) OVER (
               ORDER BY tenure
               ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
           ) AS running_monthly_revenue
    FROM subscriptions
    WHERE churn_status = 'No'
)
SELECT customer_id, tenure, monthly_charges, ROUND(running_monthly_revenue, 2) AS running_monthly_revenue
FROM retained
LIMIT 100;

-- Tenure-ordered retained customers with row position and lag/lead charges.
WITH ordered_customers AS (
    SELECT customer_id, tenure, monthly_charges,
           ROW_NUMBER() OVER (ORDER BY tenure, customer_id) AS row_num,
           LAG(monthly_charges) OVER (ORDER BY tenure, customer_id) AS prior_monthly_charge,
           LEAD(monthly_charges) OVER (ORDER BY tenure, customer_id) AS next_monthly_charge
    FROM subscriptions
)
SELECT * FROM ordered_customers
WHERE row_num <= 100;
