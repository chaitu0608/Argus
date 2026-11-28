"""Combine static findings + RAG precedent into a risk report."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from argus.config import DEFAULT_DB_DIR, SENTINEL_COLLECTION
from argus.retriever import retrieve
from argus.sentinel.heuristics import heuristic_findings
from argus.sentinel.slither_runner import run_slither

QUERY_HINT = (
    "smart contract security risk: reentrancy, access control, "
    "oracle manipulation, delegatecall, unprotected withdraw"
)


def verdict_for(score: int) -> str:
    if score >= 70:
        return "high_risk"
    if score >= 40:
        return "caution"
    return "safe"


def score_report(findings: list[dict], hits: list[dict]) -> int:
    score = 10
    for f in findings:
        sev = f.get("severity") or ""
        if sev in {"high", "critical"}:
            score += 35
        elif sev == "medium":
            score += 15
        else:
            score += 8
        if str(f.get("id", "")).upper().startswith("SWC-107") or "reentrancy" in str(f.get("title", "")).lower():
            score += 10
    if hits:
        top = hits[0]["similarity"]
        score += int(min(25, max(0, top) * 40))
        blob = " ".join((h.get("path") or "") + (h.get("document") or "")[:200] for h in hits[:3]).lower()
        if "swc-107" in blob or "reentrancy" in blob or "the-dao" in blob or "the dao" in blob:
            score += 15
    return max(0, min(100, score))


def assess_source(sol_path: Path, db_dir: str = DEFAULT_DB_DIR) -> dict:
    source = sol_path.read_text(encoding="utf-8", errors="replace")
    slither = run_slither(sol_path)
    findings = slither if slither else heuristic_findings(source)
    static_backend = "slither" if slither is not None else "heuristic"

    query = QUERY_HINT + "\n" + source[:1500]
    hits = retrieve(query, db_dir=db_dir, n_results=5, collection_name=SENTINEL_COLLECTION)
    score = score_report(findings, hits)
    verdict = verdict_for(score)

    precedent = [
        {
            "path": h["path"],
            "similarity": round(h["similarity"], 3),
            "kind": h.get("kind"),
            "excerpt": (h["document"] or "").strip().splitlines()[0][:120],
        }
        for h in hits
    ]

    explanation = (
        f"Static backend={static_backend}, {len(findings)} finding(s). "
        f"Top precedent {precedent[0]['path'] if precedent else 'none'} "
        f"(sim={precedent[0]['similarity'] if precedent else 'n/a'}). "
        f"Verdict {verdict} ({score}/100)."
    )
    if verdict == "high_risk":
        explanation += " An agent wallet should refuse to sign until a human reviews citations."

    return {
        "target": str(sol_path),
        "chain": "local",
        "risk_score": score,
        "verdict": verdict,
        "static_backend": static_backend,
        "findings": findings,
        "precedent": precedent,
        "explanation": explanation,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Assess a local Solidity file")
    parser.add_argument("--source", required=True, help="Path to .sol")
    parser.add_argument("--db", default=DEFAULT_DB_DIR)
    args = parser.parse_args()
    report = assess_source(Path(args.source), db_dir=args.db)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
