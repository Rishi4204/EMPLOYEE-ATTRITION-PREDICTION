"""Generate a realistic synthetic IBM HR-style attrition dataset."""
from __future__ import annotations
import numpy as np
import pandas as pd
from pathlib import Path

from .config import DATA_RAW, RANDOM_STATE


DEPARTMENTS = ["Research & Development", "Sales", "Human Resources"]
ROLES = {
    "Research & Development": ["Research Scientist", "Laboratory Technician", "Manufacturing Director", "Healthcare Representative", "Research Director"],
    "Sales": ["Sales Executive", "Sales Representative", "Manager"],
    "Human Resources": ["Human Resources", "Manager"],
}
EDU_FIELDS = ["Life Sciences", "Medical", "Marketing", "Technical Degree", "Other", "Human Resources"]
TRAVEL = ["Non-Travel", "Travel_Rarely", "Travel_Frequently"]
MARITAL = ["Single", "Married", "Divorced"]
GENDER = ["Male", "Female"]


def generate(n: int = 1470, seed: int = RANDOM_STATE) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    age = rng.integers(18, 60, n)
    dept = rng.choice(DEPARTMENTS, size=n, p=[0.65, 0.30, 0.05])
    role = np.array([rng.choice(ROLES[d]) for d in dept])
    travel = rng.choice(TRAVEL, size=n, p=[0.1, 0.7, 0.2])
    marital = rng.choice(MARITAL, size=n, p=[0.32, 0.46, 0.22])
    gender = rng.choice(GENDER, size=n, p=[0.6, 0.4])
    edu = rng.integers(1, 6, n)
    edu_field = rng.choice(EDU_FIELDS, size=n)
    monthly_income = np.clip(rng.normal(6500, 4700, n), 1009, 19999).astype(int)
    distance = rng.integers(1, 30, n)
    years_company = np.clip(rng.exponential(6.5, n), 0, 40).astype(int)
    years_role = np.minimum(years_company, np.clip(rng.exponential(3.5, n), 0, 18).astype(int))
    years_promo = np.minimum(years_company, rng.integers(0, 16, n))
    years_mgr = np.minimum(years_company, np.clip(rng.exponential(3, n), 0, 17).astype(int))
    total_working = np.clip(years_company + rng.integers(0, 15, n), 0, 40)
    job_level = np.clip(1 + (total_working // 6) + rng.integers(0, 2, n), 1, 5)
    job_sat = rng.integers(1, 5, n)
    env_sat = rng.integers(1, 5, n)
    wlb = rng.integers(1, 5, n)
    perf = rng.choice([3, 4], size=n, p=[0.85, 0.15])
    overtime = rng.choice(["Yes", "No"], size=n, p=[0.28, 0.72])
    stock = rng.choice([0, 1, 2, 3], size=n, p=[0.43, 0.4, 0.11, 0.06])
    num_companies = rng.integers(0, 10, n)
    training = rng.integers(0, 7, n)
    pct_hike = rng.integers(11, 26, n)
    hourly = rng.integers(30, 101, n)
    daily = rng.integers(100, 1500, n)
    monthly_rate = rng.integers(2000, 27000, n)

    # Attrition logit — realistic drivers
    z = (
        -2.4
        + 0.9 * (overtime == "Yes")
        + 0.5 * (travel == "Travel_Frequently")
        + 0.4 * (marital == "Single")
        - 0.35 * (job_sat - 2.5)
        - 0.30 * (env_sat - 2.5)
        - 0.28 * (wlb - 2.5)
        - 0.05 * (age - 35) / 5
        + 0.20 * (num_companies >= 4)
        - 0.10 * years_company
        + 0.15 * (distance > 15)
        - 0.00005 * (monthly_income - 6500)
    )
    prob = 1 / (1 + np.exp(-z))
    attr = (rng.uniform(size=n) < prob).astype(int)

    df = pd.DataFrame({
        "EmployeeNumber": np.arange(1, n + 1),
        "Age": age,
        "Attrition": np.where(attr == 1, "Yes", "No"),
        "BusinessTravel": travel,
        "DailyRate": daily,
        "Department": dept,
        "DistanceFromHome": distance,
        "Education": edu,
        "EducationField": edu_field,
        "EmployeeCount": 1,
        "EnvironmentSatisfaction": env_sat,
        "Gender": gender,
        "HourlyRate": hourly,
        "JobInvolvement": rng.integers(1, 5, n),
        "JobLevel": job_level,
        "JobRole": role,
        "JobSatisfaction": job_sat,
        "MaritalStatus": marital,
        "MonthlyIncome": monthly_income,
        "MonthlyRate": monthly_rate,
        "NumCompaniesWorked": num_companies,
        "Over18": "Y",
        "OverTime": overtime,
        "PercentSalaryHike": pct_hike,
        "PerformanceRating": perf,
        "RelationshipSatisfaction": rng.integers(1, 5, n),
        "StandardHours": 80,
        "StockOptionLevel": stock,
        "TotalWorkingYears": total_working,
        "TrainingTimesLastYear": training,
        "WorkLifeBalance": wlb,
        "YearsAtCompany": years_company,
        "YearsInCurrentRole": years_role,
        "YearsSinceLastPromotion": years_promo,
        "YearsWithCurrManager": years_mgr,
    })
    return df


def build_and_save(path: Path | None = None) -> Path:
    path = path or (DATA_RAW / "hr_attrition.csv")
    df = generate()
    df.to_csv(path, index=False)
    return path


if __name__ == "__main__":
    p = build_and_save()
    print(f"Saved {p}")
