"""Automated label audit (COVA-X §IV-E ``audit_outcome_labels_v2.py``).

A deterministic heuristic labeler predicts the campaign's pretext, tone, and
difficulty from the message prose, and the audit compares those predictions
against the spec's ground-truth labels. The resulting mismatch rate is the
label-correction-rate analogue (the paper: 49.8% -> 3.9%).

The labeler is deliberately simple and transparent — lexicons in
``quality_agent/lexicon.py``, argmax scoring — because the metric of interest
is label *self-consistency*, not classifier accuracy. Predictions with no
signal are reported as ``unverifiable`` (the paper's deferred findings)
rather than forced into a mismatch.
"""

from __future__ import annotations

from app.core.schemas import GeneratedCampaign, LabelAudit

from quality_agent.lexicon import (
    DIFFICULTY_BANDS,
    DIFFICULTY_MARKERS,
    PRETEXT_TERMS,
    TONE_MARKERS,
    term_hits,
)

# Labels the audit covers.
LABEL_KEYS = ("pretext", "tone", "difficulty")


def _texts(campaign: GeneratedCampaign) -> list[str]:
    """All prose of the campaign (subjects + bodies), for label prediction."""
    texts = []
    for message in campaign.messages:
        if message.subject:
            texts.append(message.subject)
        texts.append(message.body)
    return texts


def _winners(scores: dict[str, int]) -> list[str]:
    """Labels tied for the top non-zero score.

    Empty list means *no signal* (no term from any class hit) — distinct from a
    tie, where two or more classes share the top count. The old ``_argmax``
    collapsed both into ``None``; separating them lets the audit report genuine
    no-signal (``unverifiable``) apart from ambiguous-signal (``ambiguous``).
    """
    if not scores:
        return []
    best = max(scores.values())
    if best == 0:
        return []
    return [label for label, score in scores.items() if score == best]


def predict_pretext(campaign: GeneratedCampaign) -> list[str]:
    scores: dict[str, int] = {}
    for pretext, terms in PRETEXT_TERMS.items():
        total = 0
        for text in _texts(campaign):
            total += sum(term_hits(text, terms).values())
        scores[pretext] = total
    return _winners(scores)


def predict_tone(campaign: GeneratedCampaign) -> list[str]:
    scores: dict[str, int] = {}
    for tone, terms in TONE_MARKERS.items():
        total = 0
        for text in _texts(campaign):
            total += sum(term_hits(text, terms).values())
        scores[tone] = total
    return _winners(scores)


def predict_difficulty(campaign: GeneratedCampaign) -> str | None:
    """Red-flag count banded into easy/medium/hard.

    Urgency, requested actions, and impersonation cues weigh 1; threats and
    consequences weigh 2.
    """
    score = 0
    for text in _texts(campaign):
        for group, terms in DIFFICULTY_MARKERS.items():
            weight = 2 if group == "threat" else 1
            score += weight * sum(term_hits(text, terms).values())
    for low, high, label in DIFFICULTY_BANDS:
        if low <= score <= high:
            return label
    return None  # unreachable, but honest


def audit_labels(
    campaign: GeneratedCampaign, spec: dict | None
) -> LabelAudit:
    """Compare heuristic-implied labels against the spec's labels.

    ``spec`` is the campaign spec dict (as produced by
    ``measurement.specs.CampaignSpec.to_dict``). Without a spec there is no
    ground truth, so the audit reports itself unavailable.
    """
    if not spec:
        return LabelAudit(available=False)
    spec_labels = {key: spec.get(key) for key in LABEL_KEYS}
    # pretext/tone yield a winners list ([] = no signal, >1 = tie); difficulty
    # is a banded sum that always commits to one label.
    winners = {
        "pretext": predict_pretext(campaign),
        "tone": predict_tone(campaign),
        "difficulty": [d] if (d := predict_difficulty(campaign)) else [],
    }
    statuses: dict[str, str] = {}
    predicted_labels: dict[str, str] = {}
    mismatches: list[str] = []
    for key in LABEL_KEYS:
        w = winners[key]
        if not w:
            statuses[key] = "unverifiable"          # genuine no signal
            continue
        # achieved label: the sole winner, or "a|b" for a tie — reported as-is
        # so the achieved distribution shows the ambiguity instead of hiding it.
        predicted_labels[key] = w[0] if len(w) == 1 else "|".join(sorted(w))
        if len(w) > 1:
            statuses[key] = "ambiguous"             # tie: labeler could not commit
        elif w[0] == spec_labels.get(key):
            statuses[key] = "ok"
        else:
            statuses[key] = "mismatch"
            mismatches.append(key)
    return LabelAudit(
        available=True,
        spec_labels={k: v for k, v in spec_labels.items() if v is not None},
        predicted_labels=predicted_labels,
        statuses=statuses,
        mismatches=mismatches,
    )
