"""Creates docs/feature_dictionary.(csv|md) from the dataset and a curated description table."""
import pandas as pd
from pathlib import Path
root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root/"data/raw/hr_employee_attrition.csv")
# name: (description, feature type, role)
D = {
"Age":("Employee age in years","Numeric (discrete)","Feature"),
"Attrition":("Whether the employee left the company (Yes/No)","Binary categorical","TARGET"),
"BusinessTravel":("Travel frequency for work: Non-Travel, Travel_Rarely, Travel_Frequently","Categorical (ordinal)","Feature"),
"DailyRate":("Daily billing/pay rate","Numeric (continuous)","Feature"),
"Department":("Department: Sales, Research & Development, Human Resources","Categorical (nominal)","Feature"),
"DistanceFromHome":("Distance from home to workplace (km/miles)","Numeric (discrete)","Feature"),
"Education":("Education level 1=Below College, 2=College, 3=Bachelor, 4=Master, 5=Doctor","Categorical (ordinal)","Feature"),
"EducationField":("Field of study","Categorical (nominal)","Feature"),
"EmployeeCount":("Constant 1 for every row","Numeric (constant)","Drop (no variance)"),
"EmployeeNumber":("Unique employee ID","Identifier","Drop (identifier)"),
"EnvironmentSatisfaction":("Satisfaction with work environment 1=Low ... 4=Very High","Categorical (ordinal)","Feature"),
"Gender":("Employee gender","Categorical (nominal)","Feature - PROTECTED, fairness audit only"),
"HourlyRate":("Hourly pay rate","Numeric (continuous)","Feature"),
"JobInvolvement":("Job involvement 1=Low ... 4=Very High","Categorical (ordinal)","Feature"),
"JobLevel":("Seniority level 1-5","Categorical (ordinal)","Feature"),
"JobRole":("Job title/role","Categorical (nominal)","Feature"),
"JobSatisfaction":("Job satisfaction 1=Low ... 4=Very High","Categorical (ordinal)","Feature"),
"MaritalStatus":("Single, Married, Divorced","Categorical (nominal)","Feature - PROTECTED, fairness audit only"),
"MonthlyIncome":("Monthly income","Numeric (continuous)","Feature"),
"MonthlyRate":("Monthly rate","Numeric (continuous)","Feature"),
"NumCompaniesWorked":("Number of companies previously worked at","Numeric (discrete)","Feature"),
"Over18":("Over 18 flag (all 'Y')","Binary categorical (constant)","Drop (no variance)"),
"OverTime":("Whether the employee works overtime (Yes/No)","Binary categorical","Feature"),
"PercentSalaryHike":("Percentage salary increase at last appraisal","Numeric (discrete)","Feature"),
"PerformanceRating":("Performance rating 1=Low ... 4=Outstanding","Categorical (ordinal)","Feature"),
"RelationshipSatisfaction":("Satisfaction with relationships at work 1=Low ... 4=Very High","Categorical (ordinal)","Feature"),
"StandardHours":("Standard working hours (constant 80)","Numeric (constant)","Drop (no variance)"),
"StockOptionLevel":("Stock option level 0-3","Categorical (ordinal)","Feature"),
"TotalWorkingYears":("Total years of professional experience","Numeric (discrete)","Feature"),
"TrainingTimesLastYear":("Number of training sessions attended last year","Numeric (discrete)","Feature"),
"WorkLifeBalance":("Work-life balance 1=Bad ... 4=Best","Categorical (ordinal)","Feature"),
"YearsAtCompany":("Years at the company","Numeric (discrete)","Feature"),
"YearsInCurrentRole":("Years in the current role","Numeric (discrete)","Feature"),
"YearsSinceLastPromotion":("Years since last promotion","Numeric (discrete)","Feature"),
"YearsWithCurrManager":("Years with the current manager","Numeric (discrete)","Feature"),
}
assert set(D)==set(df.columns), set(df.columns)^set(D)
rows=[]
for c in df.columns:
    ex = ", ".join(map(str, df[c].dropna().unique()[:4]))
    rows.append({"Feature":c,"Description":D[c][0],"Type":D[c][1],"Role":D[c][2],"Pandas dtype":str(df[c].dtype),"Unique values":df[c].nunique(),"Missing":int(df[c].isna().sum()),"Example values":ex})
fd = pd.DataFrame(rows)
fd.to_csv(root/"docs/feature_dictionary.csv", index=False)
(root/"docs/feature_dictionary.md").write_text("# Feature Dictionary\n\n"+fd.to_markdown(index=False)+"\n")
print(fd.Type.str.split(" ").str[0].value_counts())
