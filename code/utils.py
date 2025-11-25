
"""
Utility helpers: seeding and run logging.
"""
from __future__ import annotations
import json, random, hashlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

try:
    import numpy as np
except ImportError:
    np = None

from .config import (
    REPORTS_RUNS, REPO_ROOT,
    SEED_NUMPY, SEED_PYTHON, SEED_TORCH,
    RunMeta
)

def set_global_seeds(seed_py: int = SEED_PYTHON, seed_np: int = SEED_NUMPY, seed_torch: int = SEED_TORCH):
    random.seed(seed_py)
    if np is not None:
        np.random.seed(seed_np)
    try:
        import torch
        torch.manual_seed(seed_torch)
        torch.cuda.manual_seed_all(seed_torch)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
    except Exception:
        pass

def _ts_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def _short_hash(s: str, n: int = 8) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:n]

def write_run_artifact(run: RunMeta, payload: Dict[str, Any]) -> Path:
    REPORTS_RUNS.mkdir(parents=True, exist_ok=True)
    ts = _ts_iso()
    fname = f"{ts}_{run.phase}_{run.tag}_{_short_hash(ts + run.phase + run.tag)}.json"
    out_path = REPORTS_RUNS / fname

    record = {
        "timestamp_utc": ts,
        "phase": run.phase,
        "tag": run.tag,
        "description": run.description,
        "payload": payload,
    }
    out_path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")

    runlog = REPO_ROOT / "RUNLOG.md"
    line = f"- {ts} | **{run.phase}** | `{run.tag}` — {run.description} → {out_path.name}\n"
    with open(runlog, "a", encoding="utf-8") as f:
        f.write(line)

    return out_path
