# Ethics Report

## 1. Why ethics matters here
Predicting who may quit affects real people's careers. A poorly governed model can discriminate, erode trust, or be misused for punitive decisions.

## 2. Key concerns and mitigations
| Concern | Risk | Mitigation |
|---|---|---|
| **Bias / discrimination** | Model may encode bias via Gender, Age, MaritalStatus (or proxies) leading to unequal treatment | Exclude protected attributes from model inputs; audit performance and selection-rate gaps across gender, age band, marital status; check proxies (e.g. JobRole, Education) |
| **Privacy & consent** | HR data is personal and sensitive | Data minimisation, remove identifiers (`EmployeeNumber`), role-based access, anonymise/aggregate reports, comply with GDPR / India DPDP Act / local law, define retention period |
| **Transparency & explainability** | "Black-box" scores erode trust | Use interpretable models or SHAP/feature importance; document model card; explain to HR what drives a risk score |
| **Fairness of use** | Score used for demotion, withheld promotion, layoffs | Policy: scores are for *supportive* retention outreach only; human-in-the-loop; no automated decisions |
| **Self-fulfilling prophecy / stigma** | Flagged employees treated as disloyal | Restrict access to scores, keep them confidential, frame as "needs support" |
| **Data quality & representativeness** | Historical bias, small groups, stale data | Document data limits; retrain regularly; monitor drift |
| **Accuracy errors** | False positives waste effort; false negatives miss at-risk staff | Report precision/recall; choose threshold with business input |
| **Accountability** | Unclear ownership | Named model owner, review board (HR + Legal + Data Science), audit log |
| **Employee rights** | Employees unaware of profiling | Be transparent in HR policy; allow queries/appeals |

## 3. Fairness checks (to run at modelling stage)
- Compare recall, precision and positive-prediction rate per group; flag gaps > 10 pp (demographic parity / equal opportunity).
- Re-evaluate after removing protected attributes and proxies.
- Publish results in the model card.

## 4. Responsible-use principles
Purpose limitation · Fairness · Transparency · Human oversight · Privacy by design · Continuous monitoring.

## 5. Note on this dataset
The data included in this repo is synthetic and contains no personal information. The real IBM HR dataset is also a fictional dataset created by IBM data scientists.
