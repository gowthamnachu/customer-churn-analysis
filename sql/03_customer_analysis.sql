USE telecomx;

-- Total, retained, and churned customer counts.
SELECT COUNT(*) AS total_customers,
       SUM(churn_status = 'Yes') AS churned_customers,
       SUM(churn_status = 'No') AS retained_customers,
       ROUND(100 * AVG(churn_status = 'Yes'), 2) AS churn_rate_pct
FROM subscriptions;

-- Customer distribution by gender.
SELECT c.gender, COUNT(*) AS customer_count,
       SUM(s.churn_status = 'Yes') AS churned_count
FROM customers c
JOIN subscriptions s ON s.customer_id = c.customer_id
GROUP BY c.gender
ORDER BY customer_count DESC;

-- Tenure distribution using seven defined bands.
SELECT CASE
           WHEN tenure <= 12 THEN '0-12 months'
           WHEN tenure <= 24 THEN '13-24 months'
           WHEN tenure <= 48 THEN '25-48 months'
           WHEN tenure <= 60 THEN '49-60 months'
           ELSE '61-72 months'
       END AS tenure_segment,
       COUNT(*) AS customer_count
FROM subscriptions
GROUP BY tenure_segment
ORDER BY MIN(tenure);

-- Customer segmentation by senior status and contract.
SELECT c.senior_citizen,
       s.contract_type,
       COUNT(*) AS customer_count,
       ROUND(100 * AVG(s.churn_status = 'Yes'), 2) AS churn_rate_pct
FROM customers c
JOIN subscriptions s ON s.customer_id = c.customer_id
GROUP BY c.senior_citizen, s.contract_type
ORDER BY churn_rate_pct DESC;
