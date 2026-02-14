import pandas as pd
import numpy as np
import json
from pathlib import Path

# ---------- Paths ----------
RAW_PATH = Path("data/raw/hr_attrition.csv")
OUT_CLEAN_PATH = Path("data/processed/employee_attrition_clean.csv")
OUT_REPORT_PATH = Path("docs/validation_report.json")

OUT_CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
OUT_REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

# ---------- Load ----------
df = pd.read_csv(RAW_PATH)

# ---------- Validation checks ----------
report = {}

report["rows"] = int(df.shape[0])
report["columns"] = int(df.shape[1])

# duplicates
if "EmployeeNumber" in df.columns:
    report["duplicate_employee_number"] = int(df["EmployeeNumber"].duplicated().sum())
else:
    report["duplicate_employee_number"] = "EmployeeNumber column not found"

# null checks (key columns)
key_cols = ["EmployeeNumber", "Attrition", "Department", "JobRole", "MonthlyIncome", "Age", "OverTime"]
present_key_cols = [c for c in key_cols if c in df.columns]
report["nulls_in_key_columns"] = {c: int(df[c].isna().sum()) for c in present_key_cols}

# range checks
if "Age" in df.columns:
    report["age_out_of_range_(<18_or_>60)"] = int(((df["Age"] < 18) | (df["Age"] > 60)).sum())

if "MonthlyIncome" in df.columns:
    report["monthly_income_non_positive"] = int((df["MonthlyIncome"] <= 0).sum())

# category checks
if "Attrition" in df.columns:
    report["attrition_unique_values"] = sorted(df["Attrition"].dropna().unique().tolist())

if "OverTime" in df.columns:
    report["overtime_unique_values"] = sorted(df["OverTime"].dropna().unique().tolist())

# ---------- Transformations (simple + interview-friendly) ----------
# 1) Standard binary target
df["Attrition_Flag"] = np.where(df["Attrition"].astype(str).str.strip().str.lower() == "yes", 1, 0)

# 2) Rule-based "risk indicators" (NOT ML)
df["Risk_Overtime_LowSatisfaction"] = np.where(
    (df["OverTime"].astype(str).str.strip().str.lower() == "yes") &
    (df["JobSatisfaction"].isin([1, 2])),
    1, 0
)

df["Risk_Stagnation"] = np.where(
    (df["YearsSinceLastPromotion"] >= 3) &
    (df["JobSatisfaction"].isin([1, 2])),
    1, 0
)

# 3) Helpful bands for Power BI visuals
df["Income_Band"] = pd.cut(
    df["MonthlyIncome"],
    bins=[-1, 3000, 7000, 12000, 10**9],
    labels=["<3k", "3k-7k", "7k-12k", "12k+"]
)

df["Tenure_Band"] = pd.cut(
    df["YearsAtCompany"],
    bins=[-1, 1, 5, 10, 10**9],
    labels=["0-1", "2-5", "6-10", "10+"]
)

# 4) Clean text columns (basic standardization)
text_cols = ["Department", "JobRole", "EducationField", "BusinessTravel", "MaritalStatus", "Gender", "OverTime"]
for c in text_cols:
    if c in df.columns:
        df[c] = df[c].astype(str).str.strip()

# ---------- Export ----------
df.to_csv(OUT_CLEAN_PATH, index=False)

with open(OUT_REPORT_PATH, "w") as f:
    json.dump(report, f, indent=2)

print("✅ Clean file saved to:", OUT_CLEAN_PATH)
print("✅ Validation report saved to:", OUT_REPORT_PATH)
print("Validation summary:", report)