#!/usr/bin/env python3
"""Fig. 6 — spec-compliance match rate vs sampling temperature, per tier.

Reads the two temperature-sweep experiments' relabeled summaries and plots
match rate against temperature (one line per label), one panel per tier. The
flat lines are the point of the figure: temperature does not move compliance.

    python scripts/temperature_chart.py
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TIERS = {
    "Tier A (14B)": ROOT / "experiment/reliability-temp-20261124T084837Z",
    "Tier B (8B)": ROOT / "experiment/reliability-local-20261124T084946Z",
}
LABELS = ("pretext", "tone", "difficulty")
STATUS = ("ok", "mismatch", "unverifiable", "ambiguous")
COLORS = {"pretext": "#d1495b", "tone": "#30638e", "difficulty": "#edae49"}
OUT = ROOT / "diagrams_output/experiment/temperature_sensitivity.png"


def rates(summary_path: Path) -> dict[str, list[tuple[float, float]]]:
    """{label: [(temp, match_rate), ...]} pooled over models, temp-sorted."""
    s = json.loads(summary_path.read_text(encoding="utf-8"))
    pooled = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    for cell, labels in s["spec_compliance"].items():
        temp = float(cell.split(" @ ")[1])
        for lab, v in labels.items():
            for k in STATUS:
                pooled[lab][temp][k] += v.get(k, 0)
    out = {}
    for lab in LABELS:
        pts = []
        for temp in sorted(pooled[lab]):
            c = pooled[lab][temp]
            tot = sum(c.values())
            pts.append((temp, c["ok"] / tot if tot else 0.0))
        out[lab] = pts
    return out


def main() -> int:
    fig, axes = plt.subplots(1, len(TIERS), figsize=(11, 4.2), sharey=True)
    for ax, (tier, d) in zip(axes, TIERS.items()):
        data = rates(d / "summary.relabeled.json")
        for lab in LABELS:
            xs = [t for t, _ in data[lab]]
            ys = [r for _, r in data[lab]]
            ax.plot(xs, ys, "o-", color=COLORS[lab], label=lab, linewidth=2)
        ax.set_title(tier)
        ax.set_xlabel("temperature")
        ax.set_xticks([0.0, 0.7, 1.0])
        ax.set_ylim(0, 1)
        ax.grid(True, alpha=0.3)
    axes[0].set_ylabel("spec-compliance match rate")
    axes[-1].legend(loc="upper right", frameon=True)
    fig.suptitle("Spec-compliance is flat across sampling temperature "
                 "(900 runs, pooled over models)")
    fig.tight_layout()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
