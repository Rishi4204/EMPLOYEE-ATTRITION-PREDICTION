"""Model training, comparison, evaluation."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
    confusion_matrix, classification_report,
)

from .config import CONFIG
from .features import build_preprocessor


@dataclass
class ModelResult:
    name: str
    accuracy: float
    precision: float
    recall: float
    f1: float
    roc_auc: float
    cv_mean: float
    cv_std: float
    confusion: list[list[int]]
    report: dict[str, Any]


def _candidates() -> dict[str, Any]:
    return {
        "Logistic Regression": LogisticRegression(max_iter=2000, class_weight="balanced", random_state=CONFIG.random_state),
        "Random Forest": RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=CONFIG.random_state, n_jobs=-1),
        "Gradient Boosting": GradientBoostingClassifier(random_state=CONFIG.random_state),
    }


def train_and_evaluate(X: pd.DataFrame, y: pd.Series) -> tuple[list[ModelResult], Pipeline, str]:
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=CONFIG.test_size, stratify=y, random_state=CONFIG.random_state
    )
    pre = build_preprocessor(X_tr)
    results: list[ModelResult] = []
    best_pipe: Pipeline | None = None
    best_score = -1.0
    best_name = ""
    for name, clf in _candidates().items():
        pipe = Pipeline([("pre", pre), ("clf", clf)])
        cv = cross_val_score(pipe, X_tr, y_tr, cv=CONFIG.cv_folds, scoring="roc_auc", n_jobs=-1)
        pipe.fit(X_tr, y_tr)
        proba = pipe.predict_proba(X_te)[:, 1]
        pred = (proba >= 0.5).astype(int)
        res = ModelResult(
            name=name,
            accuracy=accuracy_score(y_te, pred),
            precision=precision_score(y_te, pred, zero_division=0),
            recall=recall_score(y_te, pred, zero_division=0),
            f1=f1_score(y_te, pred, zero_division=0),
            roc_auc=roc_auc_score(y_te, proba),
            cv_mean=float(cv.mean()),
            cv_std=float(cv.std()),
            confusion=confusion_matrix(y_te, pred).tolist(),
            report=classification_report(y_te, pred, output_dict=True, zero_division=0),
        )
        results.append(res)
        if res.roc_auc > best_score:
            best_score = res.roc_auc
            best_pipe = pipe
            best_name = name
    return results, best_pipe, best_name


def feature_importance(pipe: Pipeline, top_n: int = 15) -> pd.DataFrame:
    pre = pipe.named_steps["pre"]
    clf = pipe.named_steps["clf"]
    try:
        names = pre.get_feature_names_out()
    except Exception:
        names = np.array([f"f{i}" for i in range(len(getattr(clf, "feature_importances_", [])))])
    if hasattr(clf, "feature_importances_"):
        imp = clf.feature_importances_
    elif hasattr(clf, "coef_"):
        imp = np.abs(clf.coef_[0])
    else:
        return pd.DataFrame(columns=["feature", "importance"])
    df = pd.DataFrame({"feature": names, "importance": imp}).sort_values("importance", ascending=False).head(top_n)
    return df.reset_index(drop=True)
