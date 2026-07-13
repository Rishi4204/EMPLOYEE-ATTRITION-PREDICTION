# Employee Attrition Prediction

![Banner](https://img.shields.io/badge/CODTECH-Internship-blueviolet?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.5-orange?style=for-the-badge&logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> Production-grade machine learning pipeline that predicts which employees are likely to leave the company, benchmarks three classifiers, and ships an interactive HTML report with EDA insights and feature importance.

**Author:** Rishikant Yadav
**Intern ID:** CITS3101

---

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Folder Structure](#folder-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Working & Output](#working--output)
- [Example](#example)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Future Improvements](#future-improvements)
- [Acknowledgements](#acknowledgements)
- [License](#license)

## Overview
Employee attrition is one of the costliest problems in HR analytics. This project ingests an IBM-style HR dataset, performs deep exploratory data analysis, engineers behavioral & tenure features, benchmarks Logistic Regression / Random Forest / Gradient Boosting with stratified CV, and produces a self-contained HTML report highlighting drivers of churn.

## Features
- Fully modular ETL + ML pipeline (SOLID, single-responsibility modules)
- Synthetic 1,470-row HR dataset generator (drop-in for real IBM HR data)
- Automated EDA — 5 dark-themed visualisations
- Feature engineering: tenure ratios, promotion gap, satisfaction index, income-per-experience
- Stratified train/test split + 5-fold CV on ROC-AUC
- Three benchmarked models with full metric leaderboard
- Dark-glassmorphism HTML dashboard + machine-readable `metrics.json`
- 5 automated `pytest` tests, GitHub Actions CI
- Jupyter walkthrough notebook

## Tech Stack
| Layer | Tools |
|-------|-------|
| Language | Python 3.10+ |
| Data | pandas, numpy |
| ML | scikit-learn |
| Viz | matplotlib, seaborn |
| Testing | pytest |
| Tooling | ruff, GitHub Actions |

## Architecture
```text
        ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
raw ──▶ │  loader.py   │──▶ │ features.py  │──▶ │   model.py   │
        └──────────────┘    └──────────────┘    └──────────────┘
                │                                     │
                ▼                                     ▼
         ┌────────────┐                       ┌──────────────┐
         │  eda.py    │────────────────┐      │  reporter.py │
         └────────────┘                ▼      └──────────────┘
                                 report.html + metrics.json
```

## Folder Structure
```
employee-attrition-prediction/
├── data/
│   ├── raw/hr_attrition.csv
│   └── processed/
├── docs/
│   ├── ARCHITECTURE.md
│   ├── METHODOLOGY.md
│   └── FINDINGS.md
├── notebooks/01_attrition_walkthrough.ipynb
├── reports/
│   ├── report.html
│   ├── metrics.json
│   └── figures/*.png
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_generator.py
│   ├── loader.py
│   ├── features.py
│   ├── eda.py
│   ├── model.py
│   ├── reporter.py
│   ├── pipeline.py
│   └── main.py
├── tests/
│   ├── test_loader.py
│   ├── test_features.py
│   ├── test_model.py
│   └── test_reporter.py
├── .github/workflows/ci.yml
├── requirements.txt
├── pyproject.toml
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── ROADMAP.md
├── PROJECT_STRUCTURE.md
└── README.md
```

## Installation
```bash
git clone https://github.com/<user>/employee-attrition-prediction.git
cd employee-attrition-prediction
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Usage
Regenerate the dataset (optional — one is bundled):
```bash
python -m src.data_generator
```
Run the full pipeline:
```bash
python -m src.pipeline
```
Open the dashboard:
```bash
open reports/report.html
```

## Screenshots
Charts land in `reports/figures/` — attrition by department, overtime, job role; income KDE; age vs tenure scatter.

## Working & Output
The pipeline logs each stage and prints a leaderboard, then writes `report.html` and `metrics.json`. The best model is chosen by test ROC-AUC.

## Example
```text
Logistic Regression  acc=0.650 f1=0.280 auc=0.679
Random Forest        acc=0.854 f1=0.044 auc=0.629
Gradient Boosting    acc=0.878 f1=0.053 auc=0.665
Best model: Logistic Regression
```

## Testing
```bash
pytest -q
```

## Troubleshooting
- **ModuleNotFoundError** → activate venv and reinstall `requirements.txt`.
- **Matplotlib backend errors on servers** → the code uses the `Agg` backend by default.
- **Class imbalance warnings** → attrition is rare (~16 %); the pipeline uses `class_weight="balanced"` and ROC-AUC as the primary metric.

## Future Improvements
- SHAP explainability panel in the report
- Threshold tuning UI (Streamlit)
- MLflow experiment tracking
- REST API deployment via FastAPI

## Acknowledgements
- IBM HR Analytics Employee Attrition & Performance dataset (schema reference)
- scikit-learn, pandas, seaborn maintainers
- CODTECH mentors for the internship opportunity

## License
Released under the [MIT License](LICENSE).

---
Built with care by **Rishikant Yadav** — Intern ID **CITS3101** — CODTECH Summer Internship 2026.

> _Maintenance note: minor documentation refresh._

## 📝 Notes

Dashboard accents shifted to a warm palette to visually separate HR analytics from other studies.
