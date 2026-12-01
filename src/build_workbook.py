"""Builds Employee_Attrition_Assignment.xlsx from docs/ and reports/tables."""
import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
root = Path(__file__).resolve().parent.parent
t = root/"reports/tables"
kpis = pd.DataFrame([
 ["Attrition rate","Leavers / average headcount","Reduce 20% in 12 months","Business"],
 ["Regretted attrition","High-performer exits / headcount","Reduce 30%","Business"],
 ["Cost of attrition","Leavers x replacement cost","Set by Finance","Business"],
 ["Retention of flagged employees","Flagged & retained / flagged","> baseline","Business"],
 ["Recall (Yes)","TP/(TP+FN)",">= 0.70","Model"],["Precision (Yes)","TP/(TP+FP)",">= 0.40","Model"],
 ["ROC-AUC","Area under ROC",">= 0.80","Model"],["Fairness gap","Max recall/selection-rate gap across groups","< 10 pp","Ethics"]],
 columns=["KPI","Definition","Target","Type"])
stake = pd.DataFrame([["HR leadership","Reduce attrition cost"],["HR business partners","Act on early-warning list"],["Line managers","Retain teams"],
 ["Finance","Replacement-cost savings"],["Executives","Talent pipeline"],["Employees","Fairness, privacy"],["Legal/Compliance","Anti-discrimination, data protection"],["Data science","Build model"]],columns=["Stakeholder","Interest"])
road = pd.DataFrame([[1,"Problem definition & planning","Week 1","Problem statement, ethics, repo"],[2,"Dataset understanding","Week 1","Feature dictionary, dataset report"],
 [3,"EDA","Weeks 2","EDA figures"],[4,"Data preparation","Week 3","Pipeline"],[5,"Modelling","Weeks 4-5","Models"],
 [6,"Evaluation & fairness","Week 6","Evaluation report"],[7,"Insights","Week 7","Presentation"],[8,"Deployment & monitoring","Week 8","Prototype"]],columns=["#","Phase","Timeline","Deliverable"])
ethics = pd.DataFrame([["Bias/discrimination","Exclude protected attrs, fairness audit"],["Privacy","Minimise data, access control, DPDP/GDPR"],["Transparency","SHAP, model card"],
 ["Misuse","Supportive use only, human in loop"],["Stigma","Confidential scores"],["Accuracy errors","Report precision/recall, tune threshold"]],columns=["Concern","Mitigation"])
sheets = {"Feature Dictionary":pd.read_csv(root/"docs/feature_dictionary.csv"),
 "Missing Values":pd.read_csv(t/"missing_values.csv").rename(columns={"Unnamed: 0":"Feature"}),
 "Attrition Distribution":pd.read_csv(t/"attrition_distribution.csv"),
 "Numeric Summary":pd.read_csv(t/"numeric_summary.csv").rename(columns={"Unnamed: 0":"Feature"}),
 "Attrition by Category":pd.read_csv(t/"attrition_rate_by_category.csv"),
 "Corr with Attrition":pd.read_csv(t/"correlation_with_attrition.csv").rename(columns={"Unnamed: 0":"Feature"}),
 "Correlation Matrix":pd.read_csv(t/"correlation_matrix.csv").rename(columns={"Unnamed: 0":"Feature"}),
 "KPIs":kpis,"Stakeholders":stake,"Roadmap":road,"Ethics":ethics}
out = root/"Employee_Attrition_Assignment.xlsx"
with pd.ExcelWriter(out) as w:
    for n,d in sheets.items(): d.to_excel(w, sheet_name=n, index=False)
wb = load_workbook(out)
for ws in wb:
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F4E78"); c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = "A2"
    for i,col in enumerate(ws.columns,1):
        m = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[get_column_letter(i)].width = min(max(10,m+2),60)
    if ws.title in ("Feature Dictionary","KPIs","Roadmap","Ethics"):
        for row in ws.iter_rows(min_row=2):
            for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(out); print("saved", out)
