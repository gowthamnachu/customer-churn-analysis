from pathlib import Path
import json
import pandas as pd
import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = PROJECT_ROOT / "dataset" / "raw" / "telco_customer_churn.csv"
PROCESSED_PATH = PROJECT_ROOT / "dataset" / "processed" / "cleaned_customer_churn.csv"
REPORTS_PATH = PROJECT_ROOT / "reports"


def load_and_clean():
    raw = pd.read_csv(RAW_PATH)
    original_shape = raw.shape

    df = raw.copy()
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["customerID"] = df["customerID"].str.strip()
    df["SeniorCitizen"] = df["SeniorCitizen"].astype("Int64")

    blank_total_charges = df["TotalCharges"].isna().sum()
    df["TotalCharges"] = df["TotalCharges"].fillna(df["tenure"] * df["MonthlyCharges"])

    integer_columns = [
        "tenure", "MonthlyCharges", "TotalCharges",
    ]
    df["tenure"] = df["tenure"].astype("int64")
    df["MonthlyCharges"] = df["MonthlyCharges"].astype("float64")
    df["TotalCharges"] = df["TotalCharges"].astype("float64")

    df["ChurnFlag"] = df["Churn"].map({"Yes": 1, "No": 0}).astype("int64")
    df["SeniorCitizenFlag"] = df["SeniorCitizen"].astype("int64")

    df["TenureSegment"] = pd.cut(
        df["tenure"],
        bins=[-1, 12, 24, 48, 60, 72],
        labels=["0-12 months", "13-24 months", "25-48 months", "49-60 months", "61-72 months"],
    ).astype("object")
    df["MonthlyChargeSegment"] = pd.cut(
        df["MonthlyCharges"],
        bins=[0, 35, 70, 100, float("inf")],
        labels=["Low (<=35)", "Medium (35-70)", "High (70-100)", "Premium (>100)"],
        include_lowest=True,
    ).astype("object")
    df["CustomerLifetimeValueEstimate"] = (
        df["tenure"] * df["MonthlyCharges"]
    ).round(2)
    df["RevenueExposure"] = (
        df["MonthlyCharges"] * df["ChurnFlag"]
    ).round(2)

    duplicate_ids = int(df["customerID"].duplicated().sum())
    df = df.drop_duplicates(subset=["customerID"], keep="first")

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False)

    summary = {
        "source": "IBM Telco Customer Churn dataset via Kaggle/IBM",
        "raw_rows": int(original_shape[0]),
        "raw_columns": int(original_shape[1]),
        "cleaned_rows": int(len(df)),
        "cleaned_columns": int(len(df.columns)),
        "blank_total_charges_before_cleaning": int(blank_total_charges),
        "duplicate_customer_ids": duplicate_ids,
        "missing_values_after_cleaning": int(df.isna().sum().sum()),
        "churned_customers": int(df["ChurnFlag"].sum()),
        "retained_customers": int((df["ChurnFlag"] == 0).sum()),
        "churn_rate": float(df["ChurnFlag"].mean()),
        "average_monthly_charges": float(df["MonthlyCharges"].mean()),
        "average_tenure": float(df["tenure"].mean()),
        "monthly_revenue_exposure": float(df["RevenueExposure"].sum()),
        "average_churned_monthly_charges": float(df.loc[df["ChurnFlag"] == 1, "MonthlyCharges"].mean()),
        "average_retained_monthly_charges": float(df.loc[df["ChurnFlag"] == 0, "MonthlyCharges"].mean()),
    }
    return df, summary


def rates_by(df, column):
    result = (
        df.groupby(column, dropna=False)
        .agg(customers=("customerID", "count"), churned=("ChurnFlag", "sum"),
             average_monthly_charges=("MonthlyCharges", "mean"),
             monthly_revenue=("MonthlyCharges", "sum"))
        .reset_index()
    )
    result["churn_rate"] = result["churned"] / result["customers"]
    result["revenue_exposure"] = result["average_monthly_charges"] * result["churned"]
    return result


if __name__ == "__main__":
    df, summary = load_and_clean()
    REPORTS_PATH.mkdir(parents=True, exist_ok=True)
    with open(REPORTS_PATH / "calculated_metrics.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))
