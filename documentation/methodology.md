# Methodology

## 1. Reference Review

The project reviewed the repository structures and BI/SQL patterns of the three provided references. Implementation and naming are original and not copied.

## 2. Dataset

The primary source is the IBM Telco Customer Churn dataset distributed through Kaggle and IBM. The raw file contains 7,043 rows and 21 columns.

## 3. Cleaning

- Preserved the raw CSV unchanged.
- Converted `TotalCharges` from text to numeric.
- Replaced 11 blanks with `tenure * MonthlyCharges`.
- Corrected numeric types.
- Verified 0 duplicate customer IDs.
- Verified 0 missing values after cleaning.
- Added analytics-only fields for churn flag, tenure segment, charge segment, descriptive lifetime-value estimate, and revenue exposure.

## 4. Analysis

The project calculates counts and rates with filtered aggregates. SQL and Python use the same denominator and metric definitions.

## 5. Revenue

Monthly revenue exposure is the sum of `MonthlyCharges` for churned customers. It is not net revenue, annualized revenue, or a forecast.

## 6. Modeling

The optional models use an 80/20 stratified split, one-hot encoding for categorical fields, and standard scaling for numeric fields. Customer ID, source labels, derived churn labels, and static snapshot outputs are excluded from the predictor feature set.
