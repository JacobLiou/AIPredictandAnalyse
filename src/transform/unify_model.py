from __future__ import annotations

import pandas as pd

from common.config import DATA_PROCESSED_DIR, DATA_RAW_DIR


KEY_COLUMNS = ["sn", "lot_id", "route_step", "station_id"]


def build_fact_quality_trace() -> str:
    test_df = pd.read_csv(DATA_RAW_DIR / "test_source.csv")
    process_df = pd.read_csv(DATA_RAW_DIR / "process_source.csv")
    equipment_df = pd.read_csv(DATA_RAW_DIR / "equipment_source.csv")

    test_df = test_df.rename(columns={"event_time": "test_event_time"})
    process_df = process_df.rename(columns={"event_time": "process_event_time"})
    equipment_df = equipment_df.rename(columns={"event_time": "equipment_event_time"})

    for col in ["test_event_time", "process_event_time", "equipment_event_time"]:
        if col in test_df.columns:
            test_df[col] = pd.to_datetime(test_df[col])
        if col in process_df.columns:
            process_df[col] = pd.to_datetime(process_df[col])
        if col in equipment_df.columns:
            equipment_df[col] = pd.to_datetime(equipment_df[col])

    fact_df = test_df.merge(process_df, on=KEY_COLUMNS, how="left")
    fact_df = fact_df.merge(equipment_df, on=KEY_COLUMNS, how="left")

    fact_df["event_time"] = fact_df["test_event_time"]
    fact_df["source_tag"] = "synthetic"

    DATA_PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_PROCESSED_DIR / "fact_quality_trace.csv"
    fact_df.to_csv(output_path, index=False)
    return str(output_path)
