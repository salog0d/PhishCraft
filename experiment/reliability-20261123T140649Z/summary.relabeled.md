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
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4:14b @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| qwen3:14b @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |

## 2 · Errors by constraint (model × temperature × check)

(no coherence failures recorded)

## 3 · Effort required (split: parse vs refinement)

> `improved` counts refined runs whose quality flags actually
> dropped after the critique — the real measure of whether
> self-refinement helps.

| model × temperature | runs | parse attempts | refine rounds | refined | improved | mean tokens | duration (s) | critic calls |
|---|---|---|---|---|---|---|---|---|
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | 50 | 1.0 | 1.44 | 39 | 12 | 9552.7 | 87.5 | 72 |
| phi4:14b @ 0.0 | 50 | 1.0 | 1.52 | 42 | 15 | 8069.0 | 106.0 | 76 |
| qwen3:14b @ 0.0 | 50 | 1.0 | 1.6 | 43 | 13 | 10624.1 | 314.9 | 80 |

## 4 · Content quality: structural flags (quality scan)

Share of completed campaigns with ≥1 quality-scan finding (the
content-quality signal, independent of the structural guarantee).

| model × temperature | flagged | total | flag rate | 95% CI |
|---|---|---|---|---|
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | 2 | 50 | 0.04 | [0.01–0.13] |
| phi4:14b @ 0.0 | 0 | 50 | 0.0 | [0.00–0.07] |
| qwen3:14b @ 0.0 | 1 | 50 | 0.02 | [0.00–0.10] |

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
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | difficulty | 26 | 24 | 0 | 0.52 | [0.39–0.65] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | pretext | 16 | 15 | 15 | 0.32 | [0.21–0.46] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | tone | 27 | 7 | 13 | 0.54 | [0.40–0.67] |
| phi4:14b @ 0.0 | difficulty | 20 | 30 | 0 | 0.4 | [0.28–0.54] |
| phi4:14b @ 0.0 | pretext | 25 | 14 | 9 | 0.5 | [0.37–0.63] |
| phi4:14b @ 0.0 | tone | 27 | 5 | 8 | 0.54 | [0.40–0.67] |
| qwen3:14b @ 0.0 | difficulty | 22 | 28 | 0 | 0.44 | [0.31–0.58] |
| qwen3:14b @ 0.0 | pretext | 27 | 9 | 6 | 0.54 | [0.40–0.67] |
| qwen3:14b @ 0.0 | tone | 24 | 14 | 5 | 0.48 | [0.35–0.61] |

## 6 · Achieved distribution (honest relabel)

What the labeler actually *detected* in the delivered prose,
independent of what was requested. This is the corpus's real
label distribution — a consumer should read this column, not only
the requested `spec` label.

| model × temperature | label | achieved distribution |
|---|---|---|
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | difficulty | easy:8, hard:17, medium:25 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | pretext | account_suspension:8, account_suspension|password_reset:1, executive_request:2, executive_request|hr_notice:1, hr_notice:3, hr_notice|shared_document:1, invoice_payment:2, invoice_payment|shared_document:1, package_delivery:2, password_reset:5, shared_document:9 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | tone | authoritative:15, authoritative|urgent:3, neutral:1, urgent:18 |
| phi4:14b @ 0.0 | difficulty | easy:16, hard:12, medium:22 |
| phi4:14b @ 0.0 | pretext | account_suspension:4, executive_request:4, hr_notice:2, hr_notice|invoice_payment:1, invoice_payment:2, it_support:1, package_delivery:3, package_delivery|shared_document:1, password_reset:6, shared_document:17 |
| phi4:14b @ 0.0 | tone | authoritative:17, authoritative|neutral:1, authoritative|urgent:9, neutral:3, urgent:12 |
| qwen3:14b @ 0.0 | difficulty | easy:15, hard:17, medium:18 |
| qwen3:14b @ 0.0 | pretext | account_suspension:5, account_suspension|hr_notice|shared_document:1, account_suspension|shared_document:2, executive_request:3, executive_request|hr_notice:1, executive_request|shared_document:1, hr_notice:3, hr_notice|shared_document:3, invoice_payment:4, package_delivery:4, password_reset:5, shared_document:12 |
| qwen3:14b @ 0.0 | tone | authoritative:25, authoritative|urgent:7, urgent:13 |
