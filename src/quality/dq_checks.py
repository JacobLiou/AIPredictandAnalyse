from __future__ import annotations

import json

import pandas as pd

from common.config import DATA_PROCESSED_DIR, METRICS_DIR


def run_dq_checks() -> str:
    fact_path = DATA_PROCESSED_DIR / "fact_quality_trace.csv"
    df = pd.read_csv(fact_path)

    key_columns = ["sn", "lot_id", "route_step", "station_id", "event_time"]
    key_completeness = float(df[key_columns].notna().all(axis=1).mean())

    duplicate_rate = float(df.duplicated(subset=["sn", "route_step", "event_time"]).mean())

    df["test_event_time"] = pd.to_datetime(df["test_event_time"], errors="coerce")
    df["process_event_time"] = pd.to_datetime(df["process_event_time"], errors="coerce")
    time_violation_rate = float((df["process_event_time"] > df["test_event_time"]).mean())

    code_map_ok_rate = float(df[["defect_code", "route_step"]].notna().all(axis=1).mean())

    summary = {
        "key_completeness": key_completeness,
        "duplicate_rate": duplicate_rate,
        "time_violation_rate": time_violation_rate,
        "code_mapping_ok_rate": code_map_ok_rate,
        "thresholds": {
            "key_completeness_min": 0.99,
            "duplicate_rate_max": 0.005,
            "time_violation_rate_max": 0.01,
            "code_mapping_ok_rate_min": 1.0,
        },
        "pass": {
            "key_completeness": key_completeness >= 0.99,
            "duplicate_rate": duplicate_rate <= 0.005,
            "time_violation_rate": time_violation_rate <= 0.01,
            "code_mapping_ok_rate": code_map_ok_rate >= 1.0,
        },
    }

    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    output_path = METRICS_DIR / "dq_summary.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    return str(output_path)
