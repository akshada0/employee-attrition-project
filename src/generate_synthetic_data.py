import numpy as np, pandas as pd, sys
out = sys.argv[1]
rng = np.random.default_rng(42)
n = 1470
age = np.clip(rng.normal(37, 9, n).round(), 18, 60).astype(int)
dept = rng.choice(["Sales","Research & Development","Human Resources"], n, p=[.31,.65,.04])
roles = {"Sales":["Sales Executive","Sales Representative","Manager"],
 "Research & Development":["Research Scientist","Laboratory Technician","Manufacturing Director","Healthcare Representative","Research Director","Manager"],
 "Human Resources":["Human Resources","Manager"]}
role = np.array([rng.choice(roles[d]) for d in dept])
level = np.clip(((age-18)/12 + rng.normal(0,.9,n)).round()+1, 1, 5).astype(int)
income = np.clip(1500 + level*2600 + rng.normal(0,1200,n), 1009, 19999).round().astype(int)
twy = np.clip((age-18)*rng.uniform(.2,.9,n), 0, 40).round().astype(int)
yac = np.minimum(np.clip(rng.gamma(2,3.2,n).round(),0,40), twy).astype(int)
yrole = np.minimum(np.clip((yac*rng.uniform(.3,1,n)).round(),0,18), yac).astype(int)
ypromo = np.minimum(np.clip((yac*rng.uniform(0,.8,n)).round(),0,15), yac).astype(int)
ymgr = np.minimum(np.clip((yac*rng.uniform(.2,1,n)).round(),0,17), yac).astype(int)
overtime = rng.choice(["Yes","No"], n, p=[.28,.72])
marital = rng.choice(["Single","Married","Divorced"], n, p=[.32,.46,.22])
travel = rng.choice(["Travel_Rarely","Travel_Frequently","Non-Travel"], n, p=[.71,.19,.10])
jobsat = rng.choice([1,2,3,4], n, p=[.2,.19,.31,.30])
envsat = rng.choice([1,2,3,4], n, p=[.19,.19,.31,.31])
wlb = rng.choice([1,2,3,4], n, p=[.05,.23,.61,.11])
stock = rng.choice([0,1,2,3], n, p=[.43,.40,.11,.06])
dist = np.clip(rng.gamma(1.6,5,n).round()+1,1,29).astype(int)
ncw = np.clip(rng.poisson(2.6,n),0,9)
z = (-1.6 + 1.5*(overtime=="Yes") - .045*(age-37) - .0003*(income-6500) - .35*(jobsat-2.7)
     - .3*(envsat-2.7) - .4*(wlb-2.8) + .6*(marital=="Single") + .7*(travel=="Travel_Frequently")
     - .4*stock + .03*dist + .08*ncw - .05*yrole + .5*(role=="Sales Representative") + rng.normal(0,.5,n))
attr = np.where(rng.random(n) < 1/(1+np.exp(-(z-1.05))), "Yes", "No")
df = pd.DataFrame({
 "Age":age,"Attrition":attr,"BusinessTravel":travel,"DailyRate":rng.integers(102,1500,n),
 "Department":dept,"DistanceFromHome":dist,"Education":rng.choice([1,2,3,4,5],n,p=[.12,.19,.39,.27,.03]),
 "EducationField":rng.choice(["Life Sciences","Medical","Marketing","Technical Degree","Other","Human Resources"],n,p=[.41,.32,.11,.09,.055,.015]),
 "EmployeeCount":1,"EmployeeNumber":np.arange(1,n+1),"EnvironmentSatisfaction":envsat,
 "Gender":rng.choice(["Male","Female"],n,p=[.6,.4]),"HourlyRate":rng.integers(30,101,n),
 "JobInvolvement":rng.choice([1,2,3,4],n,p=[.05,.26,.59,.10]),"JobLevel":level,"JobRole":role,
 "JobSatisfaction":jobsat,"MaritalStatus":marital,"MonthlyIncome":income,"MonthlyRate":rng.integers(2094,26999,n),
 "NumCompaniesWorked":ncw,"Over18":"Y","OverTime":overtime,"PercentSalaryHike":rng.integers(11,26,n),
 "PerformanceRating":rng.choice([3,4],n,p=[.85,.15]),"RelationshipSatisfaction":rng.choice([1,2,3,4],n,p=[.19,.21,.31,.29]),
 "StandardHours":80,"StockOptionLevel":stock,"TotalWorkingYears":twy,
 "TrainingTimesLastYear":rng.choice([0,1,2,3,4,5,6],n,p=[.04,.05,.37,.33,.09,.09,.03]),
 "WorkLifeBalance":wlb,"YearsAtCompany":yac,"YearsInCurrentRole":yrole,
 "YearsSinceLastPromotion":ypromo,"YearsWithCurrManager":ymgr})
df.to_csv(out, index=False)
print(df.shape, (df.Attrition=="Yes").mean())
