from __future__ import annotations

from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException

from common.config import METRICS_DIR


app = FastAPI(title="Industrial AI Demo API", version="0.1.0")


def _load_scores() -> pd.DataFrame:
    path = Path(METRICS_DIR) / "scored_samples.csv"
    if not path.exists():
        raise FileNotFoundError("scored_samples.csv not found. Run src/run_demo.py first.")
    return pd.read_csv(path)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "mode": "demo"}


@app.get("/score/{sn}")
def get_score(sn: str) -> dict[str, str | float | int]:
    try:
        df = _load_scores()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    row = df[df["sn"] == sn]
    if row.empty:
        raise HTTPException(status_code=404, detail="SN not found in demo scored samples")

    item = row.iloc[0]
    return {
        "sn": str(item["sn"]),
        "risk_score": float(item["risk_score"]),
        "risk_band": str(item["risk_band"]),
        "is_fail": int(item["is_fail"]),
        "hitl_required": "true",
    }
