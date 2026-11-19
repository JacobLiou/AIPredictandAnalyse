from __future__ import annotations

import json
from datetime import datetime, timezone

import pandas as pd

from common.config import METRICS_DIR, REPORT_DIR


def build_markdown_report() -> str:
    with open(METRICS_DIR / "dq_summary.json", "r", encoding="utf-8") as f:
        dq = json.load(f)

    with open(METRICS_DIR / "model_metrics.json", "r", encoding="utf-8") as f:
        model_metrics = json.load(f)

    top_features = pd.read_csv(METRICS_DIR / "top_features.csv").head(10)

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    lines = [
        "# Demo Report - Industrial AI Predict",
        "",
        f"- Generated at: {now}",
        "- Data source: synthetic sample",
        "- Workflow: ETL -> Unified Model -> DQ -> Training -> Explainability",
        "",
        "## Data Quality Summary",
        "",
        f"- key_completeness: {dq['key_completeness']:.4f}",
        f"- duplicate_rate: {dq['duplicate_rate']:.4f}",
        f"- time_violation_rate: {dq['time_violation_rate']:.4f}",
        f"- code_mapping_ok_rate: {dq['code_mapping_ok_rate']:.4f}",
        "",
        "## Model Metrics",
        "",
        f"- roc_auc: {model_metrics['roc_auc']:.4f}",
        f"- pr_auc: {model_metrics['pr_auc']:.4f}",
        f"- recall_at_high_risk: {model_metrics['recall_at_high_risk']:.4f}",
        f"- high_risk_threshold: {model_metrics['high_risk_threshold']:.4f}",
        "",
        "## Top Features",
        "",
        "| feature | importance |",
        "|---|---:|",
    ]

    for row in top_features.itertuples(index=False):
        lines.append(f"| {row.feature} | {row.importance:.6f} |")

    lines.extend(
        [
            "",
            "## HITL Note",
            "",
            "All risk outputs are recommendations only and require human review before any process action.",
        ]
    )

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    report_path = REPORT_DIR / "demo-report.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return str(report_path)
