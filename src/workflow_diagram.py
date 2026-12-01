"""Builds docs/workflow_diagram.png with Graphviz."""
import subprocess
from pathlib import Path
dot = r'''digraph G { rankdir=LR; node [shape=box, style="rounded,filled", fillcolor="#eaf1fb", fontname="Helvetica", fontsize=11]; edge [color="#555"];
a [label="1. Business\nUnderstanding"]; b [label="2. Data Collection\n& Dataset Review"]; c [label="3. Data Cleaning\n& Validation"]; d [label="4. EDA\n(missing, distributions,\ncorrelation)"];
e [label="5. Feature Engineering\n& Encoding"]; f [label="6. Modeling\n(LogReg, RF, XGBoost)"]; g [label="7. Evaluation\n(Recall, F1, ROC-AUC)\n+ Fairness Audit"]; h [label="8. Insights &\nRetention Actions"]; i [label="9. Deployment &\nMonitoring"];
a->b->c->d->e->f->g->h->i; g->e [style=dashed, label="iterate", fontsize=9]; i->a [style=dashed, label="feedback", fontsize=9]; }'''
out = Path(__file__).resolve().parent.parent/"docs"
(out/"workflow_diagram.dot").write_text(dot)
subprocess.run(["dot","-Tpng","-Gdpi=150",str(out/"workflow_diagram.dot"),"-o",str(out/"workflow_diagram.png")], check=True)
