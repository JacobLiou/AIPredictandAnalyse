from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Paths:
    project_root: Path
    output_root: Path
    raw_dir: Path
    processed_dir: Path
    models_dir: Path
    reports_dir: Path


def get_paths() -> Paths:
    project_root = Path(__file__).resolve().parents[2]
    output_root = project_root / "src" / "outputs"
    raw_dir = output_root / "raw"
    processed_dir = output_root / "processed"
    models_dir = output_root / "models"
    reports_dir = output_root / "reports"

    for path in [output_root, raw_dir, processed_dir, models_dir, reports_dir]:
        path.mkdir(parents=True, exist_ok=True)

    return Paths(
        project_root=project_root,
        output_root=output_root,
        raw_dir=raw_dir,
        processed_dir=processed_dir,
        models_dir=models_dir,
        reports_dir=reports_dir,
    )


_PATHS = get_paths()

# Compatibility constants used by the Phase 1 demo modules.
ROOT_DIR = _PATHS.project_root
DATA_RAW_DIR = _PATHS.raw_dir
DATA_PROCESSED_DIR = _PATHS.processed_dir
ARTIFACTS_DIR = _PATHS.output_root
REPORT_DIR = _PATHS.reports_dir
METRICS_DIR = _PATHS.models_dir


def ensure_directories() -> None:
    for path in [DATA_RAW_DIR, DATA_PROCESSED_DIR, REPORT_DIR, METRICS_DIR]:
        path.mkdir(parents=True, exist_ok=True)
