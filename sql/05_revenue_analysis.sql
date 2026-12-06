USE telecomx;

-- Average charges and monthly revenue by churn status.
SELECT churn_status,
       COUNT(*) AS customers,
       ROUND(AVG(monthly_charges), 2) AS average_monthly_charges,
       ROUND(SUM(monthly_charges), 2) AS monthly_recurring_revenue
FROM subscriptions
GROUP BY churn_status;

-- Monthly recurring revenue exposure attributable to churned customers.
SELECT ROUND(SUM(monthly_charges), 2) AS monthly_revenue_exposure
FROM subscriptions
WHERE churn_status = 'Yes';

-- Revenue and exposure by contract type.
SELECT contract_type,
       COUNT(*) AS customers,
       ROUND(SUM(monthly_charges), 2) AS total_monthly_revenue,
       ROUND(SUM(CASE WHEN churn_status = 'Yes' THEN monthly_charges ELSE 0 END), 2) AS monthly_exposure
FROM subscriptions
GROUP BY contract_type
ORDER BY monthly_exposure DESC;

-- Revenue by internet service.
SELECT s.internet_service,
       COUNT(*) AS customers,
       ROUND(SUM(sub.monthly_charges), 2) AS total_monthly_revenue,
       ROUND(SUM(CASE WHEN sub.churn_status = 'Yes' THEN sub.monthly_charges ELSE 0 END), 2) AS monthly_exposure
FROM services s
JOIN subscriptions sub ON sub.customer_id = s.customer_id
GROUP BY s.internet_service
ORDER BY monthly_exposure DESC;
