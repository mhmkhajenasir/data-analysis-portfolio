# Data Analysis Portfolio

Independent analyses of public datasets, using Python, SQL and Jupyter notebooks.

## Projects

| Project | Question | Status |
|---|---|---|
| [UK stamp duty deadline](projects/uk-stamp-duty-deadline) | How did the April 2025 stamp duty change affect house sales in England? Python, SQL (DuckDB), a control group comparison | Complete |
| [UK real pay](projects/uk-real-pay) | Has UK pay recovered from 2008 after inflation, and where? Python, APIs (Nomis, ONS), confidence intervals, regression | Complete |
| [MP rebellions](projects/mp-rebellions) | Who votes against their own party in the Commons, and why? Python, APIs (Parliament, Nomis), logistic regression, k-means clustering | Complete |

## Setup

Each project has its own folder under `projects/`, and all projects share one Python environment.

```bash
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\jupyter-lab.exe
```

Raw data is not stored in this repository. Each project includes a notebook that downloads it.
