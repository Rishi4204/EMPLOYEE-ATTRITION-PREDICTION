# Project Structure
See `README.md` § Folder Structure. Each `src/` module has a single responsibility:
- `loader.py` — ingest + validate schema
- `features.py` — feature engineering + sklearn ColumnTransformer
- `eda.py` — matplotlib/seaborn figures
- `model.py` — train/evaluate/rank
- `reporter.py` — HTML + JSON output
- `pipeline.py` — orchestrator
