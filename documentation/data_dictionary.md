# Data Dictionary

| Column | Source Type | Description |
|---|---|---|
| customerID | String | Unique anonymized customer identifier |
| gender | Category | Female or Male |
| SeniorCitizen | Integer | 1 if senior citizen, otherwise 0 |
| Partner | Category | Whether the customer has a partner |
| Dependents | Category | Whether the customer has dependents |
| tenure | Integer | Customer tenure in months |
| PhoneService | Category | Whether phone service is active |
| MultipleLines | Category | Whether multiple lines are subscribed |
| InternetService | Category | DSL, Fiber optic, or No |
| OnlineSecurity | Category | Yes, No, or No internet service |
| OnlineBackup | Category | Yes, No, or No internet service |
| DeviceProtection | Category | Yes, No, or No internet service |
| TechSupport | Category | Yes, No, or No internet service |
| StreamingTV | Category | Yes, No, or No internet service |
| StreamingMovies | Category | Yes, No, or No internet service |
| Contract | Category | Month-to-month, One year, or Two year |
| PaperlessBilling | Category | Whether paperless billing is enabled |
| PaymentMethod | Category | Billing and payment method |
| MonthlyCharges | Decimal | Monthly recurring charge |
| TotalCharges | Decimal | Total amount charged to date; 11 blanks repaired in cleaning |
| Churn | Category | Yes or No source target |
| ChurnFlag | Integer | 1 for churned, 0 for retained |
| SeniorCitizenFlag | Integer | Integer copy of senior status |
| TenureSegment | Category | 0-12, 13-24, 25-48, 49-60, or 61-72 months |
| MonthlyChargeSegment | Category | Low, medium, high, or premium charge band |
| CustomerLifetimeValueEstimate | Decimal | Tenure multiplied by monthly charges; a descriptive estimate only |
| RevenueExposure | Decimal | Monthly charge for churned customers, otherwise zero |
