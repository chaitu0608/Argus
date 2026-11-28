"""Optional Slither JSON run. Falls back silently if the tool is missing."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path


def run_slither(sol_path: Path) -> list[dict] | None:
    if shutil.which("slither") is None:
        return None
    try:
        proc = subprocess.run(
            ["slither", str(sol_path), "--json", "-"],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None

    raw = proc.stdout.strip()
    if not raw:
        return None
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return None

    detectors = payload.get("results", {}).get("detectors", [])
    findings: list[dict] = []
    for d in detectors:
        findings.append(
            {
                "source": "slither",
                "severity": (d.get("impact") or "unknown").lower(),
                "id": d.get("check") or "slither",
                "title": d.get("check") or "slither finding",
                "detail": (d.get("description") or "").split("\n")[0][:400],
            }
        )
    return findings
