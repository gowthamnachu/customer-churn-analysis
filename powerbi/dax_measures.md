# Power BI Data Model and DAX Measures

## Import

Import `dataset/processed/cleaned_customer_churn.csv` as `CustomerChurn`.

## Recommended Calculated Columns

No additional calculated column is required. The cleaned dataset contains `ChurnFlag`, `TenureSegment`, `MonthlyChargeSegment`, `CustomerLifetimeValueEstimate`, and `RevenueExposure`.

## Core DAX Measures

```DAX
Total Customers := COUNT(CustomerChurn[customerID])

Churned Customers :=
SUM(CustomerChurn[ChurnFlag])

Retained Customers :=
[Total Customers] - [Churned Customers]

Churn Rate :=
DIVIDE([Churned Customers], [Total Customers], 0)

Retention Rate :=
1 - [Churn Rate]

Average Monthly Charges :=
AVERAGE(CustomerChurn[MonthlyCharges])

Average Customer Tenure :=
AVERAGE(CustomerChurn[tenure])

Monthly Revenue Exposure :=
SUM(CustomerChurn[RevenueExposure])

Average Charges - Churned :=
CALCULATE(
    AVERAGE(CustomerChurn[MonthlyCharges]),
    CustomerChurn[Churn] = "Yes"
)

Average Charges - Retained :=
CALCULATE(
    AVERAGE(CustomerChurn[MonthlyCharges]),
    CustomerChurn[Churn] = "No"
)

Average Customer Lifetime Value Estimate :=
AVERAGE(CustomerChurn[CustomerLifetimeValueEstimate])

Selected Segment Revenue :=
CALCULATE(
    SUM(CustomerChurn[MonthlyCharges]),
    REMOVEFILTERS()
)
```

## Page Specifications

1. **Executive Overview:** KPI cards for total, churned, retained, churn rate, average monthly charges, and average tenure; overall churn, retained vs churned, contract distribution, tenure distribution, and key metric tiles.
2. **Customer Churn Analysis:** Contract, payment method, internet service, tenure segment, monthly-charge segment, and technical support.
3. **Customer Segmentation:** Demographics, senior status, tenure segments, service adoption, payment method, and high-risk profile comparison.
4. **Revenue and Retention:** Monthly revenue exposure, revenue by contract, charge difference by churn status, and retention opportunity segments.

## Interactions

- Use slicers for contract, payment method, internet service, tenure segment, senior status, and churn.
- Enable cross-filtering between all visuals.
- Use report tooltips for customer count, churn count, churn rate, and monthly revenue exposure.
- Format `[Churn Rate]` and `[Retention Rate]` as percentages.
- Format all charge measures with currency formatting.

## Manual Creation Status

Power BI Desktop and Tableau Desktop are not available in this development environment. A complete PBIX/TWBX file can not be generated honestly here. The cleaned dataset and complete measure/specification files are provided for manual creation.
