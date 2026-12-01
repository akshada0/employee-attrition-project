# Business Problem Statement

## 1. Business case
Employee attrition (voluntary or involuntary exit) is costly. Replacing an employee is commonly estimated at 50–200% of annual salary once recruiting, onboarding, lost productivity and knowledge loss are counted. High attrition in a department also lowers morale and raises workload on remaining staff, which can trigger further exits.

## 2. HR analytics and retention strategy
**HR (people) analytics** uses employee data to make evidence-based workforce decisions. Here we move from *descriptive* ("who left?") to *predictive* ("who is likely to leave?") analytics. Typical retention strategies the model can inform:
- Compensation and promotion reviews for at-risk groups
- Workload / overtime management and flexible working
- Manager coaching and career-path conversations
- Targeted engagement, training and stock-option programmes
- Better onboarding for early-tenure staff

## 3. Stakeholders
| Stakeholder | Interest |
|---|---|
| HR leadership / CHRO | Reduce attrition cost, workforce planning |
| HR business partners | Early-warning list to act on |
| Line managers | Retain team members, understand drivers |
| Finance | Replacement-cost savings, budget for retention |
| Executive leadership | Productivity, talent pipeline, strategic risk |
| Employees | Fair treatment, privacy, transparency |
| Legal / Compliance / Data privacy | Anti-discrimination law, data protection (e.g. GDPR / DPDP Act) |
| Data science team | Build and maintain the model |

## 3a. Impact of attrition
- **Financial:** recruitment, onboarding, training, vacancy cost.
- **Operational:** lost productivity, project delays, knowledge loss.
- **Cultural:** lower morale, higher workload for remaining staff, employer-brand damage.
- **Strategic:** loss of high performers/critical skills to competitors.

## 4. Problem statement
> *Predict which employees are at high risk of leaving the organisation, and identify the main drivers of attrition, so HR can intervene early with targeted retention actions and reduce avoidable attrition and its cost.*

**ML formulation:** supervised **binary classification**; target = `Attrition` (Yes = 1, No = 0). The data are **imbalanced** (≈16% Yes), so accuracy alone is misleading.

## 5. Business KPIs
| KPI | Definition | Target (example) |
|---|---|---|
| Attrition rate | Leavers ÷ average headcount | Reduce by 20% in 12 months |
| Regretted attrition rate | Exits of high performers ÷ headcount | Reduce by 30% |
| Cost of attrition | Leavers × avg replacement cost | Reduce by ₹/$ amount set by Finance |
| Retention rate of flagged employees | Flagged-and-retained ÷ flagged | > baseline |
| Time-to-fill / average tenure | Days to fill role / mean years at company | Improve |
| Employee satisfaction / eNPS | Survey score | +5 points |

**Model KPIs:** Recall (Yes class) ≥ 0.70, Precision ≥ 0.40, F1, ROC-AUC ≥ 0.80, PR-AUC; calibration; fairness gap (recall/selection-rate difference across gender, age band, marital status) < 10 percentage points.

## 6. Scope, assumptions, risks
- Scope: analysis and prediction on a historical HR snapshot; no automated HR decisions.
- Assumption: past leaving patterns are informative for the future.
- Risk: snapshot data lacks timing (when someone left) and external factors (job market, personal reasons).
- Predictions support a human conversation; they are **not** used for discipline, pay cuts or dismissal.
