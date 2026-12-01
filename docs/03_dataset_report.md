# Dataset Report

> **Important:** the CSV in `data/raw/hr_employee_attrition.csv` is a **synthetic stand-in** that reproduces the schema (35 columns, 1,470 rows, ~16% attrition) of the public *IBM HR Analytics Employee Attrition & Performance* dataset. No real employee data was available when this repo was generated. **Replace the file with the real CSV (same column names) and run `python src/eda.py` to regenerate every figure, table and the Excel workbook before submitting;** then update the numbers quoted below.

## 1. Overview
| Item | Value |
|---|---|
| Rows (employees) | 1,470 |
| Columns | 35 |
| Target | `Attrition` (Yes/No) |
| Numeric features | 26 (incl. ordinal-coded ratings) |
| Categorical features | 8 + target |
| Constant columns | `EmployeeCount`, `StandardHours`, `Over18` |
| Identifier | `EmployeeNumber` |

Full column-level details: [feature_dictionary.md](feature_dictionary.md).

## 2. Feature types
- **Numeric continuous/discrete:** Age, DailyRate, HourlyRate, MonthlyIncome, MonthlyRate, DistanceFromHome, NumCompaniesWorked, PercentSalaryHike, TotalWorkingYears, TrainingTimesLastYear, YearsAtCompany, YearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager.
- **Ordinal (coded 1–4/5):** Education, EnvironmentSatisfaction, JobInvolvement, JobLevel, JobSatisfaction, PerformanceRating, RelationshipSatisfaction, StockOptionLevel, WorkLifeBalance; BusinessTravel is ordinal text.
- **Nominal categorical:** Department, EducationField, Gender, JobRole, MaritalStatus, OverTime.
- **Target:** Attrition. **Drop:** EmployeeCount, EmployeeNumber, Over18, StandardHours.

## 3. Missing values
`reports/tables/missing_values.csv`: **0 missing values** in all columns. (The real IBM dataset is also complete.) If a refreshed dataset has gaps: impute median (numeric) / mode (categorical) inside the training pipeline only.

## 4. Attrition distribution
| Attrition | Count | % |
|---|---|---|
| No | 1,231 | 83.7 |
| Yes | 239 | 16.3 |

Class imbalance (~5:1) → use stratified splits, class weights or SMOTE (train only) and report recall/precision/PR-AUC rather than accuracy. Figure: `reports/figures/attrition_distribution.png`.

## 5. Feature distributions
See `reports/figures/feature_distributions.png` and `reports/tables/numeric_summary.csv`. Income, YearsAtCompany, YearsSinceLastPromotion and NumCompaniesWorked are right-skewed (consider log/robust scaling).

## 6. Attrition by category (`reports/tables/attrition_rate_by_category.csv`)
Observed highest-risk segments in this dataset: employees working **OverTime** (≈27% vs ≈12%), **frequent business travellers** (≈23% vs ≈12% non-travel), **Sales Representatives**, **single** employees, and low job-satisfaction / low work-life-balance groups.

## 7. Correlation matrix
`reports/figures/correlation_matrix.png`, `reports/tables/correlation_matrix.csv`. Strongest negative correlations with Attrition: JobLevel, MonthlyIncome, Age, TotalWorkingYears (≈ −0.2 to −0.3). Strong inter-feature correlation: JobLevel ↔ MonthlyIncome ↔ TotalWorkingYears ↔ Age, and YearsAtCompany ↔ YearsInCurrentRole ↔ YearsWithCurrManager (multicollinearity → regularise or select features). Correlation ≠ causation.

## 8. Data quality notes & next steps
1. Drop constant/ID columns. 2. One-hot encode nominal, ordinal-encode ordered features. 3. Scale for linear models. 4. Stratified train/validation/test split. 5. Check leakage (none obvious; all features are pre-exit snapshot).
