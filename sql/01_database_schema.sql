-- Database creation for the TelecomX churn analytics platform.
CREATE DATABASE IF NOT EXISTS telecomx
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE telecomx;

DROP TABLE IF EXISTS subscriptions;
DROP TABLE IF EXISTS services;
DROP TABLE IF EXISTS customers;

-- Core demographic and identity attributes.
CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    gender VARCHAR(10) NOT NULL,
    senior_citizen TINYINT NOT NULL,
    partner VARCHAR(3) NOT NULL,
    dependents VARCHAR(3) NOT NULL
);

-- Account and contract attributes.
CREATE TABLE subscriptions (
    customer_id VARCHAR(20) PRIMARY KEY,
    tenure INT NOT NULL,
    contract_type VARCHAR(20) NOT NULL,
    payment_method VARCHAR(30) NOT NULL,
    paperless_billing VARCHAR(3) NOT NULL,
    monthly_charges DECIMAL(10,2) NOT NULL,
    total_charges DECIMAL(12,2) NOT NULL,
    churn_status VARCHAR(3) NOT NULL,
    CONSTRAINT fk_subscription_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- Service adoption attributes.
CREATE TABLE services (
    customer_id VARCHAR(20) PRIMARY KEY,
    phone_service VARCHAR(20) NOT NULL,
    multiple_lines VARCHAR(20) NOT NULL,
    internet_service VARCHAR(20) NOT NULL,
    online_security VARCHAR(30) NOT NULL,
    online_backup VARCHAR(30) NOT NULL,
    device_protection VARCHAR(30) NOT NULL,
    tech_support VARCHAR(30) NOT NULL,
    streaming_tv VARCHAR(30) NOT NULL,
    streaming_movies VARCHAR(30) NOT NULL,
    CONSTRAINT fk_service_customer
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
