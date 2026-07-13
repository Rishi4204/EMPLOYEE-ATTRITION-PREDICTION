"""Central configuration for the attrition pipeline."""
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"

for _p in (DATA_RAW, DATA_PROCESSED, REPORTS, FIGURES):
    _p.mkdir(parents=True, exist_ok=True)

TARGET = "Attrition"
RANDOM_STATE = 42

@dataclass(frozen=True)
class PipelineConfig:
    test_size: float = 0.2
    random_state: int = RANDOM_STATE
    cv_folds: int = 5
    drop_cols: tuple[str, ...] = ("EmployeeNumber", "EmployeeCount", "Over18", "StandardHours")
    numeric_features: tuple[str, ...] = field(default_factory=tuple)
    categorical_features: tuple[str, ...] = field(default_factory=tuple)

CONFIG = PipelineConfig()
