# Project Roadmap & Workflow

![Workflow](workflow_diagram.png)

| Phase | Weeks | Activities | Deliverable |
|---|---|---|---|
| 1. Problem definition & planning | 1 | Business understanding, stakeholders, KPIs, ethics, repo setup | Problem statement, ethics report, repo |
| 2. Dataset understanding | 1 | Feature dictionary, types, target | Feature dictionary, dataset report |
| 3. EDA | 2 | Missing values, distributions, attrition split, correlation | EDA notebook, figures |
| 4. Data preparation | 3 | Cleaning, encoding, scaling, split, imbalance handling | Preprocessing pipeline |
| 5. Modelling | 4–5 | Logistic Regression, Random Forest, XGBoost; cross-validation, tuning | Trained models |
| 6. Evaluation & fairness | 6 | Recall/F1/ROC-AUC/PR-AUC, SHAP, bias audit | Evaluation report |
| 7. Insights & recommendations | 7 | Retention actions by segment, cost-benefit | Business presentation |
| 8. Deployment & monitoring | 8 | Dashboard / API, drift monitoring, retraining plan | Deployed prototype |

## Git workflow
- Branches: `main` (stable), `develop`, `feature/<name>`.
- Commit style: `type: message` (feat, docs, fix, data, eda).
- Tag milestones (`v0.1-planning`).
