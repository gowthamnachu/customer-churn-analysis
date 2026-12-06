from pathlib import Path
import nbformat
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(PROJECT_ROOT / "dataset" / "processed" / "cleaned_customer_churn.csv")

assert df.shape == (7043, 27)
assert int(df.isna().sum().sum()) == 0
assert int(df["customerID"].nunique()) == 7043
assert round(df["ChurnFlag"].mean() * 100, 2) == 26.54

for name in [
    "data_cleaning.ipynb",
    "exploratory_data_analysis.ipynb",
    "churn_prediction.ipynb",
]:
    notebook = nbformat.read(PROJECT_ROOT / "python" / name, 4)
    errors = [
        output
        for cell in notebook.cells
        if cell.cell_type == "code"
        for output in cell.get("outputs", [])
        if output.output_type == "error"
    ]
    assert not errors, f"{name} contains {len(errors)} execution error(s)"

print(
    "Validated: 7043 rows, 27 columns, 0 missing values, "
    "0 duplicate IDs, 26.54% churn, 3 notebooks without errors"
)
