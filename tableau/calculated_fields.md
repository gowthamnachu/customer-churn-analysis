# Tableau Calculated Fields

## Calculated Fields

```text
Churn Flag
IF [Churn] = "Yes" THEN 1 ELSE 0 END

Churned Customers
SUM([Churn Flag])

Retained Customers
COUNTD([Customer ID]) - SUM([Churn Flag])

Total Customers
COUNTD([Customer ID])

Churn Rate
SUM([Churn Flag]) / COUNT([Customer ID])

Retention Rate
1 - [Churn Rate]

Average Monthly Charges
AVG([Monthly Charges])

Average Customer Tenure
AVG([Tenure])

Monthly Revenue Exposure
SUM([Revenue Exposure])

Average Lifetime Value Estimate
AVG([Customer Lifetime Value Estimate])
```

The cleaned CSV uses the source-style names `customerID`, `MonthlyCharges`, `tenure`, and `ChurnFlag`. Alias fields in Tableau for presentation.

## Dashboard 1: Customer Churn Overview
- KPI: Total Customers
- KPI: Churn Rate
- KPI: Retention Rate
- Bar: Customer distribution by contract
- Pie/donut: Churn distribution

## Dashboard 2: Contract and Payment Analysis
- Contract churn rate
- Payment-method churn rate
- Subscription pattern matrix
- Interactive contract/payment filters

## Dashboard 3: Customer Behaviour Analysis
- Tenure segment distribution
- Monthly-charge distribution
- Service adoption
- Customer segments

## Dashboard 4: Retention Opportunity Analysis
- High-churn segment matrix
- Revenue exposure
- Senior and contract cross-filter
- Text recommendations panel

Use dashboard actions from contract, payment, tenure segment, and internet service charts. Apply consistent red for churn and blue/green for retained values.
