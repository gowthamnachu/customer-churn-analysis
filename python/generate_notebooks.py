from pathlib import Path
import json
import nbformat as nbf
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "dataset" / "processed" / "cleaned_customer_churn.csv"
REPORT_PATH = PROJECT_ROOT / "reports"


def md(text):
    return nbf.v4.new_markdown_cell(text)


def code(text):
    return nbf.v4.new_code_cell(text)


def save(path, cells):
    notebook = nbf.v4.new_notebook(cells=cells)
    notebook.metadata.kernelspec = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }
    nbf.write(notebook, path)


cleaning_cells = [
    md("# TelecomX Data Cleaning\n\nThis notebook cleans the IBM/Telco customer churn snapshot. The raw file is never modified."),
    code("from pathlib import Path\nimport pandas as pd\nimport numpy as np\n\nproject_root = Path.cwd().resolve().parent\nraw_path = project_root / 'dataset' / 'raw' / 'telco_customer_churn.csv'\noutput_path = project_root / 'dataset' / 'processed' / 'cleaned_customer_churn.csv'\nraw = pd.read_csv(raw_path)\nraw.shape"),
    md("## Dataset inspection"),
    code("raw.head()\n"),
    code("raw.info()\n"),
    code("raw.describe(include='all').T\n"),
    md("## Missing values and duplicate IDs"),
    code("raw.isna().sum().sort_values(ascending=False)\nraw['customerID'].duplicated().sum()\n"),
    md("`TotalCharges` is read as text because 11 blank values are present. The blank values are converted to numeric and filled with `tenure * MonthlyCharges`, which is consistent for newly enrolled customers."),
    code("df = raw.copy()\ndf['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')\nblank_total_charges = df['TotalCharges'].isna().sum()\ndf['TotalCharges'] = df['TotalCharges'].fillna(df['tenure'] * df['MonthlyCharges'])\nblank_total_charges\n"),
    md("## Type correction and validation"),
    code("df['customerID'] = df['customerID'].str.strip()\ndf['SeniorCitizen'] = df['SeniorCitizen'].astype('int64')\ndf['tenure'] = df['tenure'].astype('int64')\ndf['MonthlyCharges'] = df['MonthlyCharges'].astype('float64')\ndf['TotalCharges'] = df['TotalCharges'].astype('float64')\ndf.dtypes\n"),
    code("df['ChurnFlag'] = df['Churn'].map({'Yes': 1, 'No': 0}).astype('int64')\ndf['SeniorCitizenFlag'] = df['SeniorCitizen'].astype('int64')\ndf['TenureSegment'] = pd.cut(df['tenure'], bins=[-1,12,24,48,60,72], labels=['0-12 months','13-24 months','25-48 months','49-60 months','61-72 months']).astype('object')\ndf['MonthlyChargeSegment'] = pd.cut(df['MonthlyCharges'], bins=[0,35,70,100,float('inf')], labels=['Low (<=35)','Medium (35-70)','High (70-100)','Premium (>100)'], include_lowest=True).astype('object')\ndf['CustomerLifetimeValueEstimate'] = (df['tenure'] * df['MonthlyCharges']).round(2)\ndf['RevenueExposure'] = (df['MonthlyCharges'] * df['ChurnFlag']).round(2)\n"),
    md("## Outlier investigation"),
    code("df[['tenure','MonthlyCharges','TotalCharges']].describe()\n"),
    code("df[['tenure','MonthlyCharges','TotalCharges']].quantile([0.01,0.05,0.25,0.5,0.75,0.95,0.99])\n"),
    md("The numeric ranges are plausible for this service snapshot; no outlier rows are removed because they may represent valid high-charge customers."),
    md("## Consistency checks and export"),
    code("duplicate_ids = df['customerID'].duplicated().sum()\nunexpected_churn = set(df['Churn']) - {'Yes','No'}\nmissing_after = int(df.isna().sum().sum())\nduplicate_ids, unexpected_churn, missing_after\n"),
    code("df = df.drop_duplicates(subset=['customerID'], keep='first')\noutput_path.parent.mkdir(parents=True, exist_ok=True)\ndf.to_csv(output_path, index=False)\nprint(f'Exported {len(df):,} rows and {len(df.columns)} columns to {output_path}')\n"),
]


eda_cells = [
    md("# TelecomX Exploratory Data Analysis\n\nAll charts use the validated cleaned dataset and are interpreted for business decision-making."),
    code("from pathlib import Path\nimport pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\nsns.set_theme(style='whitegrid')\nproject_root = Path.cwd().resolve().parent\ndf = pd.read_csv(project_root / 'dataset' / 'processed' / 'cleaned_customer_churn.csv')\nprint(df.shape)\n"),
    md("## Churn distribution\n**What is analyzed:** Churned versus retained customers.\n\n**Chart:** Overall customer count and proportion."),
    code("fig, ax = plt.subplots(1, 2, figsize=(10,4))\nsns.countplot(data=df, x='Churn', palette=['#4C78A8','#F58518'], ax=ax[0])\ndf['Churn'].value_counts(normalize=True).plot(kind='pie', autopct='%1.1f%%', colors=['#4C78A8','#F58518'], ax=ax[1])\nax[1].set_ylabel('')\nplt.tight_layout()\nplt.show()\n"),
    md("**Interpretation:** The dataset is imbalanced but churn is substantial. **Business implication:** Retention strategy should be prioritized as a measurable revenue and customer-base risk."),
    md("## Churn by contract type"),
    code("contract = df.groupby('Contract')['ChurnFlag'].agg(['count','sum','mean']).reset_index()\ncontract['ChurnRatePct'] = 100 * contract['mean']\nsns.barplot(data=contract, x='Contract', y='ChurnRatePct', palette='Reds_r')\nplt.ylabel('Churn rate (%)')\nplt.title('Churn Rate by Contract Type')\nplt.show()\ncontract.sort_values('ChurnRatePct', ascending=False)\n"),
    md("**Interpretation:** Contract length is a strong churn pattern; the shortest commitment typically carries the highest observed churn rate.\n\n**Business implication:** Month-to-month customers are a primary migration and engagement target."),
    md("## Churn by tenure"),
    code("sns.histplot(data=df, x='tenure', hue='Churn', multiple='stack', bins=12, palette=['#4C78A8','#F58518'])\nplt.title('Tenure Distribution by Churn Status')\nplt.xlabel('Tenure (months)')\nplt.show()\n"),
    code("tenure = df.groupby('TenureSegment', observed=True)['ChurnFlag'].agg(['count','sum','mean']).reset_index()\ntenure['ChurnRatePct'] = 100 * tenure['mean']\nsns.barplot(data=tenure, x='TenureSegment', y='ChurnRatePct', palette='Blues_r')\nplt.xticks(rotation=30)\nplt.ylabel('Churn rate (%)')\nplt.title('Churn Rate by Tenure Segment')\nplt.show()\ntenure\n"),
    md("**Interpretation:** Early-tenure customers are the most vulnerable. **Business implication:** Improve onboarding and proactive first-year support."),
    md("## Churn by payment method"),
    code("payment = df.groupby('PaymentMethod')['ChurnFlag'].agg(['count','sum','mean']).reset_index()\npayment['ChurnRatePct'] = 100 * payment['mean']\nsns.barplot(data=payment.sort_values('ChurnRatePct', ascending=False), x='PaymentMethod', y='ChurnRatePct', palette='Oranges_r')\nplt.xticks(rotation=35, ha='right')\nplt.ylabel('Churn rate (%)')\nplt.title('Churn Rate by Payment Method')\nplt.tight_layout()\nplt.show()\npayment.sort_values('ChurnRatePct', ascending=False)\n"),
    md("**Interpretation:** Electronic check usage is associated with a notably higher churn rate than the automated methods.\n\n**Business implication:** Target manual-pay customers with billing reminders and assisted migration to automatic payment."),
    md("## Churn by monthly-charge segment"),
    code("charges = df.groupby('MonthlyChargeSegment', observed=True)['ChurnFlag'].agg(['count','sum','mean']).reset_index()\ncharges['ChurnRatePct'] = 100 * charges['mean']\nsns.barplot(data=charges, x='MonthlyChargeSegment', y='ChurnRatePct', palette='Purples_r')\nplt.xticks(rotation=20)\nplt.ylabel('Churn rate (%)')\nplt.title('Churn Rate by Monthly Charge Segment')\nplt.show()\ncharges\n"),
    md("**Interpretation:** Higher charges are associated with higher churn in this snapshot. **Business implication:** Review value perception and consider targeted bundles rather than broad discounts."),
    md("## Technical support and online security"),
    code("for column in ['TechSupport','OnlineSecurity']:\n    result = df.groupby(column)['ChurnFlag'].agg(['count','sum','mean']).reset_index()\n    result['ChurnRatePct'] = 100 * result['mean']\n    print(column)\n    display(result.sort_values('ChurnRatePct', ascending=False))\n"),
    md("**Interpretation:** Customers without support/security service options can have higher observed churn. **Business implication:** Test bundled security and support offers for at-risk segments."),
    md("## Multivariate correlation"),
    code("corr_columns = ['tenure','MonthlyCharges','TotalCharges','SeniorCitizen','ChurnFlag']\nplt.figure(figsize=(7,5))\nsns.heatmap(df[corr_columns].corr(), annot=True, fmt='.2f', cmap='RdBu_r', center=0)\nplt.title('Numeric Correlation with Churn')\nplt.tight_layout()\nplt.show()\n"),
    md("**Interpretation:** Correlation supports pattern discovery only and does not establish causation."),
]


prediction_cells = [
    md("# TelecomX Optional Churn Prediction\n\nThis predictive extension is separate from the primary descriptive analysis. The target is `ChurnFlag`; no post-churn or outcome-derived feature is included."),
    code("from pathlib import Path\nimport pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.compose import ColumnTransformer\nfrom sklearn.preprocessing import OneHotEncoder, StandardScaler\nfrom sklearn.pipeline import Pipeline\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix, classification_report\n\nproject_root = Path.cwd().resolve().parent\ndf = pd.read_csv(project_root / 'dataset' / 'processed' / 'cleaned_customer_churn.csv')\nX = df.drop(columns=['customerID','Churn','ChurnFlag','RevenueExposure','CustomerLifetimeValueEstimate','TenureSegment','MonthlyChargeSegment'])\ny = df['ChurnFlag']\n"),
    md("## Train-test split"),
    code("X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)\ncategorical = X.select_dtypes(include=['object']).columns.tolist()\nnumeric = X.select_dtypes(exclude=['object']).columns.tolist()\npreprocessor = ColumnTransformer([('categorical', OneHotEncoder(handle_unknown='ignore'), categorical), ('numeric', StandardScaler(), numeric)])\n"),
    md("## Model comparison"),
    code("models = {\n    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),\n    'Decision Tree': DecisionTreeClassifier(max_depth=6, random_state=42),\n    'Random Forest': RandomForestClassifier(n_estimators=300, min_samples_leaf=2, random_state=42, n_jobs=-1),\n}\nresults = []\nfor name, model in models.items():\n    pipeline = Pipeline([('preprocessor', preprocessor), ('model', model)])\n    pipeline.fit(X_train, y_train)\n    predicted = pipeline.predict(X_test)\n    probability = pipeline.predict_proba(X_test)[:, 1]\n    results.append({'Model': name,\n                    'Accuracy': accuracy_score(y_test, predicted),\n                    'Precision': precision_score(y_test, predicted),\n                    'Recall': recall_score(y_test, predicted),\n                    'F1': f1_score(y_test, predicted),\n                    'ROC-AUC': roc_auc_score(y_test, probability),\n                    'Confusion Matrix': str(confusion_matrix(y_test, predicted).tolist())})\npd.DataFrame(results)\n"),
    md("## Interpretation\nPrecision answers how many predicted churners actually leave. Recall answers how many actual churners the model finds. Recall is especially important for retention campaigns because missed churners represent lost intervention opportunities, while precision controls campaign cost and customer fatigue."),
]


if __name__ == "__main__":
    save(PROJECT_ROOT / "python" / "data_cleaning.ipynb", cleaning_cells)
    save(PROJECT_ROOT / "python" / "exploratory_data_analysis.ipynb", eda_cells)
    save(PROJECT_ROOT / "python" / "churn_prediction.ipynb", prediction_cells)
    print("Created three notebooks")
