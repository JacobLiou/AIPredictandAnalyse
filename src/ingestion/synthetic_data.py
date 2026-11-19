from __future__ import annotations

import numpy as np
import pandas as pd

from common.config import DATA_RAW_DIR


RANDOM_SEED = 42


def generate_synthetic_sources(n_samples: int = 1200) -> dict[str, str]:
    rng = np.random.default_rng(RANDOM_SEED)

    sn = [f"SN_{i:06d}" for i in range(1, n_samples + 1)]
    lot_id = rng.choice([f"LOT_{i:03d}" for i in range(1, 41)], size=n_samples)
    route_step = rng.choice(["SMT", "ASSEMBLY", "BURN_IN", "FCT"], size=n_samples)
    station_id = rng.choice(["ST01", "ST02", "ST03", "ST04"], size=n_samples)
    run_mode = rng.choice(["AUTO", "SEMI_AUTO"], size=n_samples, p=[0.8, 0.2])
    recipe_id = rng.choice(["RCP_A", "RCP_B", "RCP_C"], size=n_samples)

    start_time = np.datetime64("2026-08-01T00:00:00")
    minutes_offset = rng.integers(0, 60 * 24 * 7, size=n_samples)
    base_time = pd.to_datetime(start_time + minutes_offset.astype("timedelta64[m]"))

    temp_profile = rng.normal(230, 10, size=n_samples)
    pressure = rng.normal(2.3, 0.25, size=n_samples)
    speed = rng.normal(1.0, 0.12, size=n_samples)
    vib_rms = rng.normal(0.4, 0.09, size=n_samples)
    alarm_count = rng.poisson(0.6, size=n_samples)

    linear_risk = (
        (temp_profile - 230) * 0.05
        + (pressure - 2.3) * 1.1
        + (vib_rms - 0.4) * 3.0
        + alarm_count * 0.4
        + (run_mode == "SEMI_AUTO") * 0.4
    )
    fail_prob = 1.0 / (1.0 + np.exp(-linear_risk))
    is_fail = rng.binomial(1, np.clip(fail_prob, 0.03, 0.95), size=n_samples)

    defect_codes = np.where(
        is_fail == 1,
        rng.choice(["D01", "D02", "D03", "D07"], size=n_samples),
        "NONE",
    )

    process_df = pd.DataFrame(
        {
            "sn": sn,
            "lot_id": lot_id,
            "route_step": route_step,
            "station_id": station_id,
            "event_time": base_time - pd.to_timedelta(rng.integers(2, 12, size=n_samples), unit="m"),
            "temp_profile": temp_profile.round(3),
            "pressure": pressure.round(3),
            "speed": speed.round(3),
            "recipe_id": recipe_id,
        }
    )

    equipment_df = pd.DataFrame(
        {
            "sn": sn,
            "lot_id": lot_id,
            "route_step": route_step,
            "station_id": station_id,
            "event_time": base_time - pd.to_timedelta(rng.integers(1, 8, size=n_samples), unit="m"),
            "machine_id": rng.choice(["MC_A", "MC_B", "MC_C"], size=n_samples),
            "alarm_code": np.where(alarm_count > 0, "ALARM_PRESENT", "NONE"),
            "alarm_count": alarm_count,
            "run_mode": run_mode,
            "vib_rms": vib_rms.round(4),
        }
    )

    test_df = pd.DataFrame(
        {
            "sn": sn,
            "lot_id": lot_id,
            "route_step": route_step,
            "station_id": station_id,
            "event_time": base_time,
            "test_item": rng.choice(["CURRENT", "VOLTAGE", "LEAKAGE"], size=n_samples),
            "test_value": rng.normal(0.0, 1.0, size=n_samples).round(4),
            "test_result": np.where(is_fail == 1, "Fail", "Pass"),
            "defect_code": defect_codes,
            "is_fail": is_fail,
        }
    )

    DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)
    process_path = DATA_RAW_DIR / "process_source.csv"
    equipment_path = DATA_RAW_DIR / "equipment_source.csv"
    test_path = DATA_RAW_DIR / "test_source.csv"

    process_df.to_csv(process_path, index=False)
    equipment_df.to_csv(equipment_path, index=False)
    test_df.to_csv(test_path, index=False)

    return {
        "process": str(process_path),
        "equipment": str(equipment_path),
        "test": str(test_path),
    }
