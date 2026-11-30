#!/usr/bin/env python3
"""Re-score the label audit over saved campaigns — no re-generation.

The reliability matrix freezes each run's label decision at generation time
(``runs.jsonl`` -> ``quality.label_statuses``). To change *how* spec-compliance
is measured — a widened lexicon, the tie-break in ``audit_labels`` — you only
re-run the labeler over the saved ``generated_campaign.json`` files; no model
calls, no VM, seconds not hours.

This reads an experiment dir's manifest, re-audits every completed run with the
CURRENT ``quality_agent.labels.audit_labels``, and writes
``summary.relabeled.{json,md}`` beside the originals (never overwriting them) so
you can diff old measurement vs new.

    python scripts/relabel.py experiment/reliability-local-<ts>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from app.core.schemas import GeneratedCampaign  # noqa: E402
from quality_agent.labels import LABEL_KEYS, audit_labels  # noqa: E402
from reliability_matrix import analyze, markdown  # noqa: E402 — reuse aggregator


def relabel(out: Path) -> int:
    manifest = out / "runs.jsonl"
    if not manifest.exists():
        raise SystemExit(f"no manifest at {manifest}")
    rows = [json.loads(l) for l in manifest.read_text(encoding="utf-8").splitlines()
            if l.strip()]
    rows = list({r["run_id"]: r for r in rows}.values())  # last line wins

    rescored = skipped = 0
    for r in rows:
        if r.get("status") != "ok":
            skipped += 1
            continue
        camp_path = out / r["dir"] / "generated_campaign.json"
        if not camp_path.exists():
            skipped += 1
            continue
        campaign = GeneratedCampaign.model_validate_json(
            camp_path.read_text(encoding="utf-8"))
        # config is the exact spec dict the original audit used; fall back to
        # the three label fields the manifest also carries.
        spec = r.get("config") or {k: r.get(k) for k in LABEL_KEYS}
        audit = audit_labels(campaign, spec)
        q = r.setdefault("quality", {}) or {}
        q["label_statuses"] = dict(audit.statuses)
        q["label_predicted"] = dict(audit.predicted_labels)
        q["label_spec"] = dict(audit.spec_labels)
        q["label_mismatches"] = list(audit.mismatches)
        r["quality"] = q
        rescored += 1

    comp = analyze(rows)
    (out / "summary.relabeled.json").write_text(
        json.dumps(comp, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "summary.relabeled.md").write_text(
        markdown(comp, len(rows)), encoding="utf-8")
    print(f"rescored {rescored} runs ({skipped} skipped: not ok / no campaign)")
    print(f"wrote {out / 'summary.relabeled.json'}")
    print(f"wrote {out / 'summary.relabeled.md'}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python scripts/relabel.py <experiment-dir>")
    raise SystemExit(relabel(Path(sys.argv[1])))
