# src Demo (Phase 1 Lightweight)

This folder contains a Python-first offline demo for industrial AI analysis:

1. Generate synthetic source data (test/process/equipment)
2. Run ETL into a unified data model (`fact_quality_trace`)
3. Run data quality checks
4. Train a failure prediction model with explainability output
5. Build a markdown report

## Run

```bash
python -m pip install -r requirements-demo.txt
python src/run_demo.py
```

## Outputs

- Raw sample data: `src/outputs/raw/`
- Unified fact table: `src/outputs/processed/fact_quality_trace.csv`
- DQ + model metrics: `src/outputs/models/`
- Demo report: `src/outputs/reports/demo-report.md`

## Safety

- Data is synthetic only.
- Any recommendation is HITL only and must be human-approved before process action.
