"""Feature engineering & preprocessing pipeline."""
from __future__ import annotations
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer

from .config import CONFIG, TARGET


def engineer(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df = df.drop(columns=[c for c in CONFIG.drop_cols if c in df.columns], errors="ignore")
    df["IncomePerYearExp"] = df["MonthlyIncome"] / (df["TotalWorkingYears"].replace(0, 1))
    df["TenureRatio"] = df["YearsAtCompany"] / (df["TotalWorkingYears"].replace(0, 1))
    df["PromotionGap"] = df["YearsAtCompany"] - df["YearsSinceLastPromotion"]
    df["IsYoung"] = (df["Age"] < 30).astype(int)
    df["OverTimeFlag"] = (df["OverTime"] == "Yes").astype(int)
    df["SatisfactionIndex"] = (
        df["JobSatisfaction"] + df["EnvironmentSatisfaction"] + df["WorkLifeBalance"]
    ) / 3.0
    return df


def split_xy(df: pd.DataFrame):
    y = (df[TARGET] == "Yes").astype(int)
    X = df.drop(columns=[TARGET])
    return X, y


def build_preprocessor(X: pd.DataFrame) -> ColumnTransformer:
    numeric = X.select_dtypes(include=["int64", "int32", "float64", "float32"]).columns.tolist()
    categorical = X.select_dtypes(include=["object", "category"]).columns.tolist()

    num_pipe = Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])
    cat_pipe = Pipeline([
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    return ColumnTransformer([
        ("num", num_pipe, numeric),
        ("cat", cat_pipe, categorical),
    ])
