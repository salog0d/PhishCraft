# Reliability matrix — summary (450 executions recorded)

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
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4:14b @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4:14b @ 0.7 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4:14b @ 1.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| qwen3:14b @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| qwen3:14b @ 0.7 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| qwen3:14b @ 1.0 | 50 | 49 | 1 | 49 | 1.0 | [0.93–1.00] |

## 2 · Errors by constraint (model × temperature × check)

(no coherence failures recorded)

## 3 · Effort required (split: parse vs refinement)

> `improved` counts refined runs whose quality flags actually
> dropped after the critique — the real measure of whether
> self-refinement helps.

| model × temperature | runs | parse attempts | refine rounds | refined | improved | mean tokens | duration (s) | critic calls |
|---|---|---|---|---|---|---|---|---|
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | 50 | 1.0 | 1.38 | 36 | 10 | 9278.4 | 86.3 | 69 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | 50 | 1.0 | 1.32 | 35 | 12 | 9021.7 | 83.1 | 66 |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | 50 | 1.02 | 1.54 | 42 | 17 | 10076.6 | 96.8 | 77 |
| phi4:14b @ 0.0 | 50 | 1.0 | 1.52 | 42 | 15 | 8069.0 | 116.9 | 76 |
| phi4:14b @ 0.7 | 50 | 1.0 | 1.38 | 38 | 11 | 7609.4 | 118.7 | 69 |
| phi4:14b @ 1.0 | 50 | 1.0 | 1.28 | 37 | 19 | 7239.7 | 109.7 | 64 |
| qwen3:14b @ 0.0 | 50 | 1.0 | 1.6 | 43 | 13 | 10658.7 | 325.1 | 80 |
| qwen3:14b @ 0.7 | 50 | 1.02 | 1.54 | 43 | 16 | 10380.3 | 317.1 | 77 |
| qwen3:14b @ 1.0 | 49 | 1.0 | 1.37 | 39 | 14 | 9488.1 | 279.8 | 67 |

## 4 · Content quality: structural flags (quality scan)

Share of completed campaigns with ≥1 quality-scan finding (the
content-quality signal, independent of the structural guarantee).

| model × temperature | flagged | total | flag rate | 95% CI |
|---|---|---|---|---|
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | 1 | 50 | 0.02 | [0.00–0.10] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | 1 | 50 | 0.02 | [0.00–0.10] |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | 1 | 50 | 0.02 | [0.00–0.10] |
| phi4:14b @ 0.0 | 0 | 50 | 0.0 | [0.00–0.07] |
| phi4:14b @ 0.7 | 0 | 50 | 0.0 | [0.00–0.07] |
| phi4:14b @ 1.0 | 1 | 50 | 0.02 | [0.00–0.10] |
| qwen3:14b @ 0.0 | 1 | 50 | 0.02 | [0.00–0.10] |
| qwen3:14b @ 0.7 | 0 | 50 | 0.0 | [0.00–0.07] |
| qwen3:14b @ 1.0 | 2 | 49 | 0.0408 | [0.01–0.14] |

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
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | difficulty | 25 | 25 | 0 | 0.5 | [0.37–0.63] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | pretext | 18 | 14 | 14 | 0.36 | [0.24–0.50] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | tone | 26 | 8 | 12 | 0.52 | [0.39–0.65] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | difficulty | 26 | 24 | 0 | 0.52 | [0.39–0.65] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | pretext | 14 | 18 | 10 | 0.28 | [0.17–0.42] |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | tone | 20 | 7 | 16 | 0.4 | [0.28–0.54] |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | difficulty | 22 | 28 | 0 | 0.44 | [0.31–0.58] |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | pretext | 19 | 20 | 4 | 0.38 | [0.26–0.52] |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | tone | 22 | 5 | 13 | 0.44 | [0.31–0.58] |
| phi4:14b @ 0.0 | difficulty | 20 | 30 | 0 | 0.4 | [0.28–0.54] |
| phi4:14b @ 0.0 | pretext | 25 | 14 | 9 | 0.5 | [0.37–0.63] |
| phi4:14b @ 0.0 | tone | 27 | 5 | 8 | 0.54 | [0.40–0.67] |
| phi4:14b @ 0.7 | difficulty | 23 | 27 | 0 | 0.46 | [0.33–0.60] |
| phi4:14b @ 0.7 | pretext | 19 | 12 | 16 | 0.38 | [0.26–0.52] |
| phi4:14b @ 0.7 | tone | 30 | 9 | 4 | 0.6 | [0.46–0.72] |
| phi4:14b @ 1.0 | difficulty | 29 | 21 | 0 | 0.58 | [0.44–0.71] |
| phi4:14b @ 1.0 | pretext | 26 | 13 | 9 | 0.52 | [0.39–0.65] |
| phi4:14b @ 1.0 | tone | 29 | 9 | 2 | 0.58 | [0.44–0.71] |
| qwen3:14b @ 0.0 | difficulty | 22 | 28 | 0 | 0.44 | [0.31–0.58] |
| qwen3:14b @ 0.0 | pretext | 27 | 8 | 8 | 0.54 | [0.40–0.67] |
| qwen3:14b @ 0.0 | tone | 23 | 15 | 5 | 0.46 | [0.33–0.60] |
| qwen3:14b @ 0.7 | difficulty | 25 | 25 | 0 | 0.5 | [0.37–0.63] |
| qwen3:14b @ 0.7 | pretext | 27 | 13 | 6 | 0.54 | [0.40–0.67] |
| qwen3:14b @ 0.7 | tone | 20 | 16 | 5 | 0.4 | [0.28–0.54] |
| qwen3:14b @ 1.0 | difficulty | 24 | 25 | 0 | 0.4898 | [0.36–0.63] |
| qwen3:14b @ 1.0 | pretext | 27 | 9 | 5 | 0.551 | [0.41–0.68] |
| qwen3:14b @ 1.0 | tone | 21 | 13 | 5 | 0.4286 | [0.30–0.57] |

## 6 · Achieved distribution (honest relabel)

What the labeler actually *detected* in the delivered prose,
independent of what was requested. This is the corpus's real
label distribution — a consumer should read this column, not only
the requested `spec` label.

| model × temperature | label | achieved distribution |
|---|---|---|
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | difficulty | easy:10, hard:15, medium:25 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | pretext | account_suspension:5, account_suspension|shared_document:1, executive_request:2, hr_notice:3, hr_notice|shared_document:2, invoice_payment:5, invoice_payment|package_delivery:1, package_delivery:2, password_reset:5, shared_document:10 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.0 | tone | authoritative:17, authoritative|urgent:4, neutral:1, urgent:16 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | difficulty | easy:9, hard:10, medium:31 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | pretext | account_suspension:2, account_suspension|it_support:1, account_suspension|shared_document:1, executive_request:5, executive_request|hr_notice:1, executive_request|shared_document:1, hr_notice:2, hr_notice|shared_document:3, invoice_payment:4, invoice_payment|shared_document:1, package_delivery:3, password_reset:7, shared_document:9 |
| ministral-3:14b-instruct-2512-q8_0 @ 0.7 | tone | authoritative:16, authoritative|urgent:7, urgent:11 |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | difficulty | easy:15, hard:9, medium:26 |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | pretext | account_suspension:6, account_suspension|invoice_payment:1, account_suspension|shared_document:1, executive_request:3, executive_request|hr_notice:1, executive_request|invoice_payment:1, hr_notice:4, hr_notice|shared_document:2, invoice_payment:3, package_delivery:3, package_delivery|shared_document:1, password_reset:6, shared_document:14 |
| ministral-3:14b-instruct-2512-q8_0 @ 1.0 | tone | authoritative:14, authoritative|urgent:9, neutral|urgent:1, urgent:13 |
| phi4:14b @ 0.0 | difficulty | easy:16, hard:12, medium:22 |
| phi4:14b @ 0.0 | pretext | account_suspension:4, executive_request:4, hr_notice:2, hr_notice|invoice_payment:1, invoice_payment:2, it_support:1, package_delivery:3, package_delivery|shared_document:1, password_reset:6, shared_document:17 |
| phi4:14b @ 0.0 | tone | authoritative:17, authoritative|neutral:1, authoritative|urgent:9, neutral:3, urgent:12 |
| phi4:14b @ 0.7 | difficulty | easy:11, hard:13, medium:26 |
| phi4:14b @ 0.7 | pretext | account_suspension:5, executive_request:4, hr_notice:2, hr_notice|shared_document:2, invoice_payment:2, package_delivery:2, password_reset:5, password_reset|shared_document:1, shared_document:11 |
| phi4:14b @ 0.7 | tone | authoritative:18, authoritative|friendly|urgent:1, authoritative|neutral:1, authoritative|urgent:5, neutral:2, urgent:19 |
| phi4:14b @ 1.0 | difficulty | easy:8, hard:15, medium:27 |
| phi4:14b @ 1.0 | pretext | account_suspension:5, executive_request:5, executive_request|hr_notice:1, hr_notice:2, invoice_payment:5, invoice_payment|shared_document:1, it_support:1, package_delivery:3, password_reset:5, shared_document:13 |
| phi4:14b @ 1.0 | tone | authoritative:18, authoritative|friendly:1, authoritative|neutral:1, authoritative|urgent:7, neutral:3, neutral|urgent:1, urgent:17 |
| qwen3:14b @ 0.0 | difficulty | easy:16, hard:17, medium:17 |
| qwen3:14b @ 0.0 | pretext | account_suspension:5, account_suspension|hr_notice|shared_document:1, account_suspension|shared_document:2, executive_request:3, executive_request|hr_notice:1, hr_notice:3, hr_notice|shared_document:3, invoice_payment:3, package_delivery:4, password_reset:5, shared_document:12 |
| qwen3:14b @ 0.0 | tone | authoritative:26, authoritative|urgent:7, urgent:12 |
| qwen3:14b @ 0.7 | difficulty | easy:10, hard:16, medium:24 |
| qwen3:14b @ 0.7 | pretext | account_suspension:5, account_suspension|shared_document:2, executive_request:5, executive_request|shared_document:1, hr_notice:4, invoice_payment:4, it_support|shared_document:1, package_delivery:3, password_reset:5, shared_document:14 |
| qwen3:14b @ 0.7 | tone | authoritative:26, authoritative|urgent:9, urgent:10 |
| qwen3:14b @ 1.0 | difficulty | easy:14, hard:18, medium:17 |
| qwen3:14b @ 1.0 | pretext | account_suspension:4, account_suspension|invoice_payment|shared_document:1, account_suspension|shared_document:2, executive_request:5, executive_request|hr_notice|shared_document:1, hr_notice:7, hr_notice|shared_document:1, invoice_payment:3, invoice_payment|shared_document:2, it_support:2, package_delivery:3, package_delivery|shared_document:1, password_reset:6, shared_document:6 |
| qwen3:14b @ 1.0 | tone | authoritative:24, authoritative|urgent:10, urgent:10 |
