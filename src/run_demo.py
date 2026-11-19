from __future__ import annotations

from common.config import ensure_directories
from ingestion.synthetic_data import generate_synthetic_sources
from modeling.train_predictor import train_failure_predictor
from quality.dq_checks import run_dq_checks
from reports.build_report import build_markdown_report
from transform.unify_model import build_fact_quality_trace


def main() -> None:
    ensure_directories()

    sources = generate_synthetic_sources()
    fact_path = build_fact_quality_trace()
    dq_path = run_dq_checks()
    model_outputs = train_failure_predictor()
    report_path = build_markdown_report()

    print("Industrial AI demo completed.")
    print(f"Sources: {sources}")
    print(f"Unified fact table: {fact_path}")
    print(f"DQ summary: {dq_path}")
    print(f"Model outputs: {model_outputs}")
    print(f"Report: {report_path}")


if __name__ == "__main__":
    main()
