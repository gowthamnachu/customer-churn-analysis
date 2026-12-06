USE telecomx;

-- Import staging. Replace /secure/path with the local server-visible CSV path.
CREATE TABLE IF NOT EXISTS raw_telco_churn (
    customer_id VARCHAR(20),
    gender VARCHAR(10),
    senior_citizen TINYINT,
    partner VARCHAR(3),
    dependents VARCHAR(3),
    tenure INT,
    phone_service VARCHAR(20),
    multiple_lines VARCHAR(20),
    internet_service VARCHAR(20),
    online_security VARCHAR(30),
    online_backup VARCHAR(30),
    device_protection VARCHAR(30),
    tech_support VARCHAR(30),
    streaming_tv VARCHAR(30),
    streaming_movies VARCHAR(30),
    contract_type VARCHAR(20),
    paperless_billing VARCHAR(3),
    payment_method VARCHAR(30),
    monthly_charges DECIMAL(10,2),
    total_charges DECIMAL(12,2),
    churn_status VARCHAR(3)
);

-- Example MySQL 8 server-side import:
-- LOAD DATA INFILE '/secure/path/telco_customer_churn.csv'
-- INTO TABLE raw_telco_churn
-- CHARACTER SET utf8mb4
-- FIELDS TERMINATED BY ',' ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 LINES
-- (customer_id, gender, senior_citizen, partner, dependents, tenure,
--  phone_service, multiple_lines, internet_service, online_security,
--  online_backup, device_protection, tech_support, streaming_tv,
--  streaming_movies, contract_type, paperless_billing, payment_method,
--  monthly_charges, @total_charges, churn_status)
-- SET total_charges = NULLIF(@total_charges, '');

-- Remove leading/trailing whitespace from text identifiers and categorical fields.
UPDATE customers
SET customer_id = TRIM(customer_id),
    gender = TRIM(gender),
    partner = TRIM(partner),
    dependents = TRIM(dependents);

-- Replace missing or invalid TotalCharges with tenure times monthly charges.
-- This mirrors the notebook cleaning rule for the 11 blank source records.
UPDATE subscriptions
SET total_charges = tenure * monthly_charges
WHERE total_charges IS NULL OR total_charges < 0;

-- Reject impossible tenure values if they are introduced during future imports.
DELETE FROM subscriptions
WHERE tenure < 0;

-- Validation: no customer should appear in subscriptions more than once.
SELECT customer_id, COUNT(*) AS duplicate_count
FROM subscriptions
GROUP BY customer_id
HAVING COUNT(*) > 1;
