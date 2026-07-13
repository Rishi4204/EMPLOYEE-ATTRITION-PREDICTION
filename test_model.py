"""CSV ingestion with schema validation."""
from __future__ import annotations
from pathlib import Path
import pandas as pd

from .config import DATA_RAW, TARGET

REQUIRED = {TARGET, "Age", "Department", "JobRole", "MonthlyIncome", "OverTime"}


def load(path: Path | str | None = None) -> pd.DataFrame:
    path = Path(path) if path else DATA_RAW / "hr_attrition.csv"
    if not path.exists():
        from .data_generator import build_and_save
        build_and_save(path)
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df
