# Reliability matrix — summary (150 executions recorded)

## 1 · Delivery guarantee (assembler baseline, not a model result)

Every completed campaign passes all five coherence checks **by
construction**: the deterministic assembler stamps persona, tracking
token, schedule, references and provenance, so the model's prose cannot
break structural coherence. A 100 % pass rate here is an invariant of the
pipeline — it does **not** measure the LLM, only that the assembler holds.
The real model signal is the *content* quality (label audit, quality
flags) reported separately.

Rates are computed **among completed campaigns**; failed/timeout runs are
listed separately so a guarantee number never hides dropped executions.

| model × temperature | total | completed | failed/timeout | all_passed | rate (completed) | 95% CI |
|---|---|---|---|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| qwen3:8b-q4km-20261110 @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |

## 2 · Errors by constraint (model × temperature × check)

(no coherence failures recorded)

## 3 · Effort required (split: parse vs refinement)

> `improved` counts refined runs whose quality flags actually
> dropped after the critique — the real measure of whether
> self-refinement helps.

| model × temperature | runs | parse attempts | refine rounds | refined | improved | mean tokens | duration (s) | critic calls |
|---|---|---|---|---|---|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | 50 | 1.6 | 1.12 | 30 | 5 | 8174.8 | 68.9 | 56 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | 50 | 1.0 | 1.48 | 38 | 20 | 7615.2 | 40.2 | 74 |
| qwen3:8b-q4km-20261110 @ 0.0 | 50 | 1.02 | 1.24 | 35 | 11 | 9388.3 | 258.9 | 62 |

## 4 · Content quality: structural flags (quality scan)

Share of completed campaigns with ≥1 quality-scan finding (the
content-quality signal, independent of the structural guarantee).

| model × temperature | flagged | total | flag rate | 95% CI |
|---|---|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | 10 | 50 | 0.2 | [0.11–0.33] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | 9 | 50 | 0.18 | [0.10–0.31] |
| qwen3:8b-q4km-20261110 @ 0.0 | 0 | 50 | 0.0 | [0.00–0.07] |

## 5 · Spec compliance (label audit) — separate from the guarantee

`match_rate` = share of completed campaigns whose generated prose
the deterministic labeler reads as matching the requested label.
(`unverifiable` = no signal; not counted as a match.)

> **Reading the CI:** two rows whose 95% CIs overlap are **not** a
> distinguishable difference at this sample size — the point rates
> can look far apart and still be noise. The CI also depends on the
> labeler being calibrated (see the gold-label validation); it
> quantifies sampling error, not the labeler's own bias.

| model × temperature | label | ok | mismatch | unverifiable | match rate | 95% CI |
|---|---|---|---|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | difficulty | 27 | 23 | 0 | 0.54 | [0.40–0.67] |
| llama3.1:8b-q4km-20261110 @ 0.0 | pretext | 17 | 20 | 3 | 0.34 | [0.22–0.48] |
| llama3.1:8b-q4km-20261110 @ 0.0 | tone | 25 | 12 | 6 | 0.5 | [0.37–0.63] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | difficulty | 24 | 26 | 0 | 0.48 | [0.35–0.61] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | pretext | 20 | 12 | 12 | 0.4 | [0.28–0.54] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | tone | 17 | 15 | 9 | 0.34 | [0.22–0.48] |
| qwen3:8b-q4km-20261110 @ 0.0 | difficulty | 27 | 23 | 0 | 0.54 | [0.40–0.67] |
| qwen3:8b-q4km-20261110 @ 0.0 | pretext | 19 | 10 | 11 | 0.38 | [0.26–0.52] |
| qwen3:8b-q4km-20261110 @ 0.0 | tone | 21 | 18 | 8 | 0.42 | [0.29–0.56] |

## 6 · Achieved distribution (honest relabel)

What the labeler actually *detected* in the delivered prose,
independent of what was requested. This is the corpus's real
label distribution — a consumer should read this column, not only
the requested `spec` label.

| model × temperature | label | achieved distribution |
|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | difficulty | easy:10, hard:21, medium:19 |
| llama3.1:8b-q4km-20261110 @ 0.0 | pretext | account_suspension:2, account_suspension|password_reset:2, account_suspension|shared_document:1, executive_request:4, executive_request|hr_notice:1, executive_request|hr_notice|shared_document:1, executive_request|shared_document:2, hr_notice:1, invoice_payment:1, invoice_payment|shared_document:3, it_support:2, package_delivery:2, password_reset:3, shared_document:22 |
| llama3.1:8b-q4km-20261110 @ 0.0 | tone | authoritative:13, authoritative|urgent:7, neutral:4, urgent:20 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | difficulty | easy:18, hard:15, medium:17 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | pretext | account_suspension:6, account_suspension|hr_notice|password_reset:1, account_suspension|password_reset:1, account_suspension|shared_document:1, executive_request:4, executive_request|shared_document:1, hr_notice:1, hr_notice|shared_document:1, it_support|shared_document:1, package_delivery:5, password_reset:4, shared_document:12 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | tone | authoritative:16, authoritative|friendly:2, authoritative|urgent:6, friendly:7, friendly|urgent:1, urgent:9 |
| qwen3:8b-q4km-20261110 @ 0.0 | difficulty | easy:9, hard:19, medium:22 |
| qwen3:8b-q4km-20261110 @ 0.0 | pretext | account_suspension:3, account_suspension|invoice_payment:1, account_suspension|password_reset:2, executive_request:2, executive_request|hr_notice:1, hr_notice:2, hr_notice|invoice_payment|shared_document:1, hr_notice|shared_document:1, invoice_payment:1, invoice_payment|shared_document:1, it_support:1, package_delivery:1, package_delivery|shared_document:3, password_reset:5, shared_document:14 |
| qwen3:8b-q4km-20261110 @ 0.0 | tone | authoritative:29, authoritative|urgent:3, neutral:1, urgent:9 |
