# TelecomX Database Schema

## Database

`telecomx` using UTF-8 character set.

## Tables

### customers
- `customer_id` primary key
- `gender`
- `senior_citizen`
- `partner`
- `dependents`

### subscriptions
- `customer_id` primary/foreign key
- `tenure`
- `contract_type`
- `payment_method`
- `paperless_billing`
- `monthly_charges`
- `total_charges`
- `churn_status`

### services
- `customer_id` primary/foreign key
- `phone_service`
- `multiple_lines`
- `internet_service`
- `online_security`
- `online_backup`
- `device_protection`
- `tech_support`
- `streaming_tv`
- `streaming_movies`

## Relationship

`customers` 1-to-1 `subscriptions` and 1-to-1 `services`.
