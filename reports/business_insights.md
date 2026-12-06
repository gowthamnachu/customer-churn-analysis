# TelecomX Business Insights Report

## Executive Summary

The snapshot contains 7,043 customers. A total of 1,869 customers are marked churned and 5,174 are retained, producing an overall churn rate of **26.54%**. Churned customers have average monthly charges of **$74.44**, compared with **$61.27** for retained customers. The estimate of monthly revenue associated with churned customers is **$139,130.85**.

This is descriptive analysis of a static snapshot. The results identify associations, not causes.

## 1. Contract Type

- **Business question:** Which contract type has the highest churn rate?
- **Analysis:** SQL/Python grouped `Contract` and calculated churned customers divided by all customers.
- **Actual result:** Month-to-month **42.71%** (1,655 of 3,875); one-year **11.27%** (166 of 1,473); two-year **2.83%** (48 of 1,695).
- **Interpretation:** Month-to-month subscriptions have substantially higher observed churn.
- **Business implication:** They represent the largest immediate retention opportunity.
- **Recommended action:** Offer loyalty incentives, annual-plan migration benefits, and proactive renewal conversations.

## 2. Payment Method

- **Business question:** Which payment method has the highest churn rate?
- **Analysis:** SQL/Python grouped `PaymentMethod`.
- **Actual result:** Electronic check **45.29%** (1,071 of 2,365), followed by mailed check **19.11%**, bank transfer **16.71%**, and credit card **15.24%**.
- **Interpretation:** Manual-payment behavior is associated with higher churn.
- **Business implication:** Billing friction or weaker commitment may coexist with this payment pattern.
- **Recommended action:** Provide an assisted transition to automatic payments and send pre-due-date reminders.

## 3. Tenure

- **Business question:** How does tenure relate to churn?
- **Analysis:** Tenure was grouped into 0-12, 13-24, 25-48, 49-60, and 61-72 month segments.
- **Actual result:** 0-12 months **47.44%**; 13-24 months **28.71%**; 25-48 months **20.39%**; 49-60 months **14.42%**; 61-72 months **6.61%**.
- **Interpretation:** Churn decreases sharply as tenure increases.
- **Business implication:** Early lifecycle engagement is the highest-value intervention window.
- **Recommended action:** Add onboarding success calls, 30/90/180-day health checks, and a first-year retention program.

## 4. Services and Retention

- **Business question:** Which service combinations are associated with retention?
- **Analysis:** Churn rates were calculated for technical support and online security.
- **Actual result:** Technical support has **15.17%** churn when present versus **41.64%** without it. Online security has **14.61%** churn when present versus **41.77%** without it.
- **Interpretation:** Customers with these add-on services have materially lower observed churn. Customers with no internet service also show low churn (**7.40%**), but this group uses a separate limited-service offering.
- **Business implication:** Support and security are potentially valuable retention features, though they may also correlate with customer fit or package type.
- **Recommended action:** Trial bundles and educate at-risk customers about support and security benefits.

## 5. Monthly Charges

- **Business question:** How do monthly charges differ between churned and retained customers?
- **Analysis:** Grouped averages and charge bands.
- **Actual result:** Churned customers average **$74.44** monthly; retained customers average **$61.27**. The high-charge band ($70-$100) has **37.82%** churn and the premium band (over $100) has **28.05%** churn.
- **Interpretation:** Higher charges and churn are associated, but the relationship is not uniform.
- **Business implication:** Price-value mismatch may affect retention.
- **Recommended action:** Review product value for high-charge customers and test targeted plan optimization rather than universal discounting.

## 6. Priority Customer Groups

- **Business question:** Which customer groups represent the greatest retention opportunity?
- **Analysis:** Combined segment rates and customer counts.
- **Actual result:** Month-to-month, 0-12 month tenure, and electronic check customers are especially high risk. Senior citizens have **41.68%** churn compared with **23.61%** for non-senior customers. Fiber-optic customers have **41.89%** churn.
- **Interpretation:** Senior + month-to-month + early-tenure combinations can require focused treatment, while fiber-optic pricing or service experience may also need investigation.
- **Business implication:** Broad campaigns may underperform; prioritizing high-count, high-risk segments improves likely outreach efficiency.
- **Recommended action:** Create priority segments using tenure, contract, payment method, monthly charge, internet type, and add-on adoption.

## 7. Monthly Revenue Exposure

- **Business question:** What is the estimated monthly revenue exposure from churn?
- **Analysis:** Sum of monthly charges for customers with `ChurnFlag = 1`.
- **Actual result:** **$139,130.85** in monthly recurring revenue exposure.
- **Interpretation:** This is the revenue currently represented by churned customers' monthly service charges, not a forecast of future losses.
- **Business implication:** The one-year baseline exposure is $1,669,570.20 if the same monthly run rate is simply multiplied by 12, but that is only a scaling illustration, not a validated forecast.
- **Recommended action:** Track prevented monthly revenue, campaign cost, and customer response rather than using churn alone as ROI.

## 8. Recommended Retention Strategy

1. **Early-life intervention:** Onboarding and 30/90/180-day success outreach.
2. **Contract conversion:** Incentives for month-to-month customers to move to longer contracts.
3. **Payment modernization:** Automatic-payment migration and electronic-check reminders.
4. **Service value:** Bundle or trial technical support and online security.
5. **Fiber experience review:** Investigate service reliability and value for fiber customers.
6. **Senior-customer support:** Offer accessible assistance and simplified plan review.
7. **Charge-based targeting:** Review high-charge plans for perceived value without broad margin-reducing discounts.
