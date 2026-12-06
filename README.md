# TelecomX Customer Churn Analysis & Business Intelligence Platform

An original end-to-end customer churn analytics portfolio project for a fictional telecommunications company.

## Table of Contents

- [Project Overview](#project-overview)
- [Business Questions](#business-questions)
- [Dataset](#dataset)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [Analysis Workflow](#analysis-workflow)
- [Key Results](#key-results)
- [Dashboard Implementation](#dashboard-implementation)
- [Optional Prediction](#optional-prediction)
- [Installation](#installation)
- [Execution](#execution)
- [Limitations](#limitations)
- [Future Enhancements](#future-enhancements)

## Project Overview

TelecomX wants to understand why customers leave, identify high-risk segments, estimate revenue exposure, and prioritize retention interventions. This project combines MySQL analytics, Python cleaning and EDA, dashboard specifications, and descriptive business recommendations.

## Business Questions

1. What percentage of customers churn?
2. Which segments have the highest churn?
3. Does contract type influence retention?
4. How does tenure affect churn?
5. Which payment methods have higher churn?
6. Does monthly pricing influence churn?
7. Which service combinations support retention?
8. What revenue is associated with churned customers?
9. Which segments should be prioritized?
10. Which retention strategies should be tested?

## Dataset

- **Source:** IBM Telco Customer Churn, distributed by Kaggle and IBM
- **Kaggle:** https://www.kaggle.com/datasets/blastchar/telco-customer-churn
- **IBM mirror:** https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
- **Records:** 7,043
- **Source columns:** 21
- **Churned:** 1,869
- **Retained:** 5,174
- **License/usage:** No explicit dataset license is asserted here. Kaggle usage is subject to the Kaggle dataset page and terms. Use the raw data for analysis and permitted portfolio/educational purposes.
- **Raw data:** `dataset/raw/telco_customer_churn.csv`
- **Processed data:** `dataset/processed/cleaned_customer_churn.csv`

See [data_dictionary.md](documentation/data_dictionary.md) for fields and [methodology.md](documentation/methodology.md) for cleaning and analysis decisions.

## Technology Stack

- MySQL 8.0
- Python 3
- Pandas and NumPy
- Matplotlib and Seaborn
- Jupyter Notebook
- Scikit-learn for the optional model
- Power BI: specification and DAX measures prepared
- Tableau: calculated fields and dashboard specification prepared
- Git and GitHub

## Repository Structure

```text
customer-churn-analysis/
├── dataset/
│   ├── raw/telco_customer_churn.csv
│   └── processed/cleaned_customer_churn.csv
├── sql/
│   ├── 01_database_schema.sql
│   ├── 02_data_cleaning.sql
│   ├── 03_customer_analysis.sql
│   ├── 04_churn_analysis.sql
│   ├── 05_revenue_analysis.sql
│   └── 06_advanced_analytics.sql
├── python/
│   ├── data_cleaning.ipynb
│   ├── exploratory_data_analysis.ipynb
│   ├── churn_prediction.ipynb
│   └── generate_notebooks.py
├── powerbi/
│   └── dax_measures.md
├── tableau/
│   └── calculated_fields.md
├── reports/
│   ├── business_insights.md
│   ├── retention_recommendations.md
│   ├── calculated_metrics.json
│   └── segment_metrics.json
├── documentation/
│   ├── data_dictionary.md
│   ├── database_schema.md
│   └── methodology.md
├── requirements.txt
├── README.md
└── LICENSE
```

## Analysis Workflow

1. Preserve the raw dataset.
2. Convert `TotalCharges` to numeric and repair 11 blanks using tenure times monthly charge.
3. Verify no duplicate customer IDs or missing values remain.
4. Engineer churn, tenure, charge-segment, lifetime-value-estimate, and revenue-exposure fields.
5. Execute SQL and Python segment aggregations.
6. Interpret bivariate and multivariate patterns.
7. Prepare BI models and dashboard specifications.
8. Execute optional churn models with a stratified split.

## Key Results

| Metric | Result |
|---|---:|
| Total customers | 7,043 |
| Churned customers | 1,869 |
| Retained customers | 5,174 |
| Overall churn rate | 26.54% |
| Average monthly charges | $64.76 |
| Average tenure | 32.37 months |
| Churned-customer average monthly charge | $74.44 |
| Retained-customer average monthly charge | $61.27 |
| Monthly revenue exposure | $139,130.85 |

| Segment | Churned / Customers | Churn Rate |
|---|---:|---:|
| Month-to-month contract | 1,655 / 3,875 | 42.71% |
| Electronic check | 1,071 / 2,365 | 45.29% |
| Tenure 0-12 months | 1,037 / 2,186 | 47.44% |
| Fiber optic | 1,297 / 3,096 | 41.89% |
| Senior citizen | 476 / 1,142 | 41.68% |
| No technical support | 1,446 / 3,473 | 41.64% |
| No online security | 1,461 / 3,498 | 41.77% |

See [business_insights.md](reports/business_insights.md) for SQL/Python analysis, interpretation, implication, and recommended actions.

## Dashboard Implementation

### Power BI

The [DAX and dashboard specification](powerbi/dax_measures.md) defines all core measures and four report pages:

- Executive Overview
- Customer Churn Analysis
- Customer Segmentation
- Revenue and Retention Analysis

Power BI Desktop is not installed in this environment, so no `.pbix` file is claimed or generated. All data and measure definitions are ready for manual Power BI Desktop creation.

### Tableau

The [Tableau calculated fields and dashboard specification](tableau/calculated_fields.md) provides four dashboard layouts and interactions. Tableau Desktop is not available, so no `.twb` or `.twbx` file is claimed or generated.

## Optional Prediction

Three scikit-learn models were trained on an 80/20 stratified split.

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 80.55% | 65.72% | 55.88% | 60.40% | 84.19% |
| Decision Tree | 79.13% | 63.42% | 50.53% | 56.25% | 83.45% |
| Random Forest | 79.42% | 64.48% | 50.00% | 56.33% | 83.54% |

Logistic Regression achieved the strongest recall and ROC-AUC. Precision controls campaign waste, while recall controls missed churn opportunities. The model is a prioritization aid and is not the primary churn-insight method.

## Installation

```bash
cd customer-churn-analysis
python -m pip install -r requirements.txt
```

MySQL 8.0 is optional for SQL execution. Power BI Desktop and Tableau Desktop require their respective local applications.

## Execution

```bash
python python/data_processing.py
jupyter nbconvert --to notebook --execute python/data_cleaning.ipynb --inplace
jupyter nbconvert --to notebook --execute python/exploratory_data_analysis.ipynb --inplace
jupyter nbconvert --to notebook --execute python/churn_prediction.ipynb --inplace
```

## Limitations

- The dataset is a static customer snapshot, not a longitudinal event log.
- It is not possible to calculate month-over-month churn trends or customer-level dates.
- Lifetime-value estimates are tenure multiplied by monthly charges, not accounting or contract-value calculations.
- Monthly revenue exposure is the sum of churned customers' current monthly charges.
- Observed correlations do not establish that a contract, payment type, or service caused churn.
- The ML model is an analytical demo and should not automatically trigger retention actions without validation.

## Future Enhancements

- Incremental data ingestion and data warehouse fact/dimension modeling
- Temporal churn labels and cohort analysis
- Cost-sensitive churn optimization
- SHAP or permutation-based model explanation
- Campaign A/B testing and incremental lift measurement
- Data-quality monitoring and scheduled refresh

## Reference Review

Repository structures and patterns were reviewed in the following public references:

- https://github.com/ArtiSinghDA/customer-churn-analytics-platform
- https://github.com/ahassas/telco-churn-analysis
- https://github.com/gianguyen-analytics/customer_churn_analysis
