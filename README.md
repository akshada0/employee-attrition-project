# Employee Attrition – Problem Definition & Planning

Assignment: *Employee Attrition Problem Definition and Planning* (business understanding, dataset understanding, problem formulation, basic EDA, planning).

> ⚠️ `data/raw/hr_employee_attrition.csv` is a **synthetic stand-in** with the IBM HR Analytics schema. Replace it with the real CSV and run `python src/eda.py && python src/build_feature_dictionary.py` to refresh everything.

## Deliverables
| Deliverable | File |
|---|---|
| Business Problem Statement | [docs/01_business_problem_statement.md](docs/01_business_problem_statement.md) |
| Feature Dictionary | [docs/feature_dictionary.md](docs/feature_dictionary.md) / `.csv` |
| Dataset Report | [docs/03_dataset_report.md](docs/03_dataset_report.md) |
| Workflow Diagram | [docs/workflow_diagram.png](docs/workflow_diagram.png) |
| Ethics Report | [docs/04_ethics_report.md](docs/04_ethics_report.md) |
| Project Roadmap | [docs/05_project_roadmap.md](docs/05_project_roadmap.md) |
| EDA figures / tables | `reports/figures`, `reports/tables` |
| Summary workbook | `Employee_Attrition_Assignment.xlsx` |

## Structure
```
data/raw/           dataset
docs/               deliverables
src/                eda.py, build_feature_dictionary.py, workflow_diagram.py, generate_synthetic_data.py
reports/            figures + tables
```
## Run
```bash
pip install -r requirements.txt
python src/eda.py
```
