USE telecomx;

-- Churn rate by contract type.
SELECT contract_type,
       COUNT(*) AS customers,
       SUM(churn_status = 'Yes') AS churned,
       ROUND(100 * AVG(churn_status = 'Yes'), 2) AS churn_rate_pct
FROM subscriptions
GROUP BY contract_type
ORDER BY churn_rate_pct DESC;

-- Churn rate by payment method.
SELECT payment_method,
       COUNT(*) AS customers,
       SUM(churn_status = 'Yes') AS churned,
       ROUND(100 * AVG(churn_status = 'Yes'), 2) AS churn_rate_pct
FROM subscriptions
GROUP BY payment_method
ORDER BY churn_rate_pct DESC;

-- Churn rate by internet service.
SELECT s.internet_service,
       COUNT(*) AS customers,
       SUM(sub.churn_status = 'Yes') AS churned,
       ROUND(100 * AVG(sub.churn_status = 'Yes'), 2) AS churn_rate_pct
FROM services s
JOIN subscriptions sub ON sub.customer_id = s.customer_id
GROUP BY s.internet_service
ORDER BY churn_rate_pct DESC;

-- Churn rate by tenure segment.
SELECT CASE
           WHEN tenure <= 12 THEN '0-12 months'
           WHEN tenure <= 24 THEN '13-24 months'
           WHEN tenure <= 48 THEN '25-48 months'
           WHEN tenure <= 60 THEN '49-60 months'
           ELSE '61-72 months'
       END AS tenure_segment,
       COUNT(*) AS customers,
       SUM(churn_status = 'Yes') AS churned,
       ROUND(100 * AVG(churn_status = 'Yes'), 2) AS churn_rate_pct
FROM subscriptions
GROUP BY tenure_segment
ORDER BY MIN(tenure);

-- Churn rate by monthly-charge band.
SELECT CASE
           WHEN monthly_charges <= 35 THEN 'Low (<=35)'
           WHEN monthly_charges <= 70 THEN 'Medium (35-70)'
           WHEN monthly_charges <= 100 THEN 'High (70-100)'
           ELSE 'Premium (>100)'
       END AS charge_segment,
       COUNT(*) AS customers,
       SUM(churn_status = 'Yes') AS churned,
       ROUND(100 * AVG(churn_status = 'Yes'), 2) AS churn_rate_pct
FROM subscriptions
GROUP BY charge_segment
ORDER BY MIN(monthly_charges);
