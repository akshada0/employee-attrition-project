"""Basic EDA: missing values, distributions, attrition distribution, correlation matrix.
Usage: python src/eda.py [path_to_csv]   (default: data/raw/hr_employee_attrition.csv)
Swap in the real IBM HR Attrition CSV (same schema) and re-run to regenerate all outputs."""
import sys, pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from pathlib import Path
root = Path(__file__).resolve().parent.parent
csv = Path(sys.argv[1]) if len(sys.argv) > 1 else root/"data/raw/hr_employee_attrition.csv"
fig_dir, tab_dir = root/"reports/figures", root/"reports/tables"
df = pd.read_csv(csv)
sns.set_theme(style="whitegrid")

# Missing values
miss = pd.DataFrame({"missing_count": df.isna().sum(), "missing_pct": (df.isna().mean()*100).round(2)})
miss.to_csv(tab_dir/"missing_values.csv")

# Attrition distribution
ad = df.Attrition.value_counts().rename_axis("Attrition").reset_index(name="count")
ad["pct"] = (ad["count"]/len(df)*100).round(2); ad.to_csv(tab_dir/"attrition_distribution.csv", index=False)
plt.figure(figsize=(5,4)); ax = sns.countplot(x="Attrition", data=df, palette=["#4c72b0","#c44e52"], hue="Attrition", legend=False)
for p in ax.patches: ax.annotate(int(p.get_height()), (p.get_x()+p.get_width()/2, p.get_height()), ha="center", va="bottom")
plt.title("Attrition distribution"); plt.tight_layout(); plt.savefig(fig_dir/"attrition_distribution.png", dpi=150); plt.close()

# Numeric summary + distributions
num = df.select_dtypes("number").drop(columns=["EmployeeCount","StandardHours","EmployeeNumber"])
num.describe().T.round(2).to_csv(tab_dir/"numeric_summary.csv")
cols = ["Age","MonthlyIncome","DistanceFromHome","TotalWorkingYears","YearsAtCompany","YearsSinceLastPromotion","NumCompaniesWorked","PercentSalaryHike"]
fig, axes = plt.subplots(2,4, figsize=(16,7))
for a,c in zip(axes.ravel(), cols): sns.histplot(df, x=c, hue="Attrition", bins=25, ax=a, element="step")
plt.tight_layout(); plt.savefig(fig_dir/"feature_distributions.png", dpi=130); plt.close()

# Attrition rate by categorical feature
cats = ["OverTime","BusinessTravel","Department","JobRole","MaritalStatus","EducationField","Gender","JobSatisfaction","WorkLifeBalance","StockOptionLevel"]
rows = []
for c in cats:
    r = df.groupby(c).Attrition.apply(lambda s: (s=="Yes").mean()*100).round(2)
    for k,v in r.items(): rows.append({"feature":c,"value":k,"attrition_rate_pct":v})
pd.DataFrame(rows).to_csv(tab_dir/"attrition_rate_by_category.csv", index=False)
fig, axes = plt.subplots(2,5, figsize=(20,8))
for a,c in zip(axes.ravel(), cats):
    r = df.groupby(c).Attrition.apply(lambda s:(s=="Yes").mean()*100)
    r.plot.bar(ax=a, color="#c44e52"); a.set_title(c); a.set_ylabel("Attrition %"); a.tick_params(axis="x", labelrotation=45)
plt.tight_layout(); plt.savefig(fig_dir/"attrition_rate_by_category.png", dpi=110); plt.close()

# Correlation matrix (numeric + target encoded)
d2 = num.copy(); d2["Attrition"] = (df.Attrition=="Yes").astype(int)
corr = d2.corr().round(3); corr.to_csv(tab_dir/"correlation_matrix.csv")
plt.figure(figsize=(14,11)); sns.heatmap(corr, cmap="coolwarm", center=0, annot=False, square=True)
plt.title("Correlation matrix (numeric features + Attrition)"); plt.tight_layout(); plt.savefig(fig_dir/"correlation_matrix.png", dpi=130); plt.close()
corr["Attrition"].drop("Attrition").sort_values().round(3).to_csv(tab_dir/"correlation_with_attrition.csv", header=["corr_with_attrition"])
print("EDA done. rows:", len(df), "attrition %:", round((df.Attrition=="Yes").mean()*100,2))
