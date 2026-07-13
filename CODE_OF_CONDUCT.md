"""Orchestration entry point."""
from __future__ import annotations
import logging
from .loader import load
from .features import engineer, split_xy
from .eda import run as run_eda
from .model import train_and_evaluate, feature_importance
from .reporter import build_html, build_json

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("attrition")


def run() -> None:
    log.info("Loading data…")
    df_raw = load()
    log.info("Running EDA…")
    figures = run_eda(df_raw)
    log.info("Engineering features…")
    df = engineer(df_raw)
    X, y = split_xy(df)
    log.info("Training models…")
    results, best_pipe, best_name = train_and_evaluate(X, y)
    for r in results:
        log.info(f"  {r.name:20s} acc={r.accuracy:.3f} f1={r.f1:.3f} auc={r.roc_auc:.3f}")
    log.info(f"Best model: {best_name}")
    feat_df = feature_importance(best_pipe)
    html = build_html(df_raw, results, best_name, feat_df, figures)
    js = build_json(results, best_name, feat_df)
    log.info(f"Wrote {html}")
    log.info(f"Wrote {js}")


if __name__ == "__main__":
    run()
