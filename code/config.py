
"""
Global config: paths, seeds, and run metadata.
"""
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

DATA_RAW = REPO_ROOT / "data_raw"
DATA_STAGE = REPO_ROOT / "data_stage"
REPORTS_RUNS = REPO_ROOT / "reports" / "runs"
REPORTS_FIGURES = REPO_ROOT / "reports" / "figures"
REPORTS_TABLES = REPO_ROOT / "reports" / "tables"

for p in [DATA_RAW, DATA_STAGE, REPORTS_RUNS, REPORTS_FIGURES, REPORTS_TABLES]:
    p.mkdir(parents=True, exist_ok=True)

SEED_NUMPY = 42
SEED_PYTHON = 42
SEED_TORCH = 42

@dataclass
class RunMeta:
    phase: str
    tag: str
    description: str = ""
