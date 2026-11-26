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
| llama3.1:8b-q4km-20261110 @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| llama3.1:8b-q4km-20261110 @ 0.7 | 50 | 49 | 1 | 49 | 1.0 | [0.93–1.00] |
| llama3.1:8b-q4km-20261110 @ 1.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| qwen3:8b-q4km-20261110 @ 0.0 | 50 | 48 | 2 | 48 | 1.0 | [0.93–1.00] |
| qwen3:8b-q4km-20261110 @ 0.7 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |
| qwen3:8b-q4km-20261110 @ 1.0 | 50 | 50 | 0 | 50 | 1.0 | [0.93–1.00] |

## 2 · Errors by constraint (model × temperature × check)

(no coherence failures recorded)

## 3 · Effort required (split: parse vs refinement)

> `improved` counts refined runs whose quality flags actually
> dropped after the critique — the real measure of whether
> self-refinement helps.

| model × temperature | runs | parse attempts | refine rounds | refined | improved | mean tokens | duration (s) | critic calls |
|---|---|---|---|---|---|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | 50 | 1.54 | 1.18 | 33 | 14 | 8130.1 | 65.7 | 59 |
| llama3.1:8b-q4km-20261110 @ 0.7 | 49 | 1.37 | 1.18 | 35 | 18 | 7869.3 | 72.0 | 58 |
| llama3.1:8b-q4km-20261110 @ 1.0 | 50 | 1.16 | 1.22 | 33 | 15 | 7276.5 | 64.0 | 61 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | 50 | 1.0 | 1.44 | 37 | 16 | 7694.5 | 47.1 | 72 |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | 50 | 1.02 | 1.36 | 36 | 15 | 7238.5 | 39.1 | 68 |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | 50 | 1.04 | 1.5 | 41 | 15 | 7647.8 | 39.4 | 75 |
| qwen3:8b-q4km-20261110 @ 0.0 | 48 | 1.0 | 1.21 | 33 | 10 | 9170.0 | 258.8 | 58 |
| qwen3:8b-q4km-20261110 @ 0.7 | 50 | 1.0 | 1.4 | 42 | 20 | 9933.6 | 291.3 | 70 |
| qwen3:8b-q4km-20261110 @ 1.0 | 50 | 1.0 | 1.42 | 39 | 12 | 9936.3 | 296.5 | 71 |

## 4 · Content quality: structural flags (quality scan)

Share of completed campaigns with ≥1 quality-scan finding (the
content-quality signal, independent of the structural guarantee).

| model × temperature | flagged | total | flag rate | 95% CI |
|---|---|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | 11 | 50 | 0.22 | [0.13–0.35] |
| llama3.1:8b-q4km-20261110 @ 0.7 | 11 | 49 | 0.2245 | [0.13–0.36] |
| llama3.1:8b-q4km-20261110 @ 1.0 | 9 | 50 | 0.18 | [0.10–0.31] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | 7 | 50 | 0.14 | [0.07–0.26] |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | 7 | 50 | 0.14 | [0.07–0.26] |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | 5 | 50 | 0.1 | [0.04–0.21] |
| qwen3:8b-q4km-20261110 @ 0.0 | 0 | 48 | 0.0 | [0.00–0.07] |
| qwen3:8b-q4km-20261110 @ 0.7 | 2 | 50 | 0.04 | [0.01–0.13] |
| qwen3:8b-q4km-20261110 @ 1.0 | 2 | 50 | 0.04 | [0.01–0.13] |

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
| llama3.1:8b-q4km-20261110 @ 0.0 | difficulty | 33 | 17 | 0 | 0.66 | [0.52–0.78] |
| llama3.1:8b-q4km-20261110 @ 0.0 | pretext | 21 | 21 | 0 | 0.42 | [0.29–0.56] |
| llama3.1:8b-q4km-20261110 @ 0.0 | tone | 29 | 7 | 8 | 0.58 | [0.44–0.71] |
| llama3.1:8b-q4km-20261110 @ 0.7 | difficulty | 30 | 19 | 0 | 0.6122 | [0.47–0.74] |
| llama3.1:8b-q4km-20261110 @ 0.7 | pretext | 16 | 20 | 7 | 0.3265 | [0.21–0.47] |
| llama3.1:8b-q4km-20261110 @ 0.7 | tone | 17 | 6 | 16 | 0.3469 | [0.23–0.49] |
| llama3.1:8b-q4km-20261110 @ 1.0 | difficulty | 27 | 23 | 0 | 0.54 | [0.40–0.67] |
| llama3.1:8b-q4km-20261110 @ 1.0 | pretext | 24 | 15 | 6 | 0.48 | [0.35–0.61] |
| llama3.1:8b-q4km-20261110 @ 1.0 | tone | 17 | 7 | 15 | 0.34 | [0.22–0.48] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | difficulty | 23 | 27 | 0 | 0.46 | [0.33–0.60] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | pretext | 19 | 13 | 11 | 0.38 | [0.26–0.52] |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | tone | 17 | 15 | 9 | 0.34 | [0.22–0.48] |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | difficulty | 24 | 26 | 0 | 0.48 | [0.35–0.61] |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | pretext | 20 | 12 | 12 | 0.4 | [0.28–0.54] |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | tone | 14 | 12 | 13 | 0.28 | [0.17–0.42] |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | difficulty | 18 | 32 | 0 | 0.36 | [0.24–0.50] |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | pretext | 22 | 12 | 12 | 0.44 | [0.31–0.58] |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | tone | 13 | 15 | 10 | 0.26 | [0.16–0.40] |
| qwen3:8b-q4km-20261110 @ 0.0 | difficulty | 26 | 22 | 0 | 0.5417 | [0.40–0.67] |
| qwen3:8b-q4km-20261110 @ 0.0 | pretext | 17 | 10 | 11 | 0.3542 | [0.23–0.50] |
| qwen3:8b-q4km-20261110 @ 0.0 | tone | 21 | 16 | 8 | 0.4375 | [0.31–0.58] |
| qwen3:8b-q4km-20261110 @ 0.7 | difficulty | 28 | 22 | 0 | 0.56 | [0.42–0.69] |
| qwen3:8b-q4km-20261110 @ 0.7 | pretext | 18 | 20 | 8 | 0.36 | [0.24–0.50] |
| qwen3:8b-q4km-20261110 @ 0.7 | tone | 18 | 11 | 15 | 0.36 | [0.24–0.50] |
| qwen3:8b-q4km-20261110 @ 1.0 | difficulty | 25 | 25 | 0 | 0.5 | [0.37–0.63] |
| qwen3:8b-q4km-20261110 @ 1.0 | pretext | 20 | 18 | 8 | 0.4 | [0.28–0.54] |
| qwen3:8b-q4km-20261110 @ 1.0 | tone | 16 | 17 | 11 | 0.32 | [0.21–0.46] |

## 6 · Achieved distribution (honest relabel)

What the labeler actually *detected* in the delivered prose,
independent of what was requested. This is the corpus's real
label distribution — a consumer should read this column, not only
the requested `spec` label.

| model × temperature | label | achieved distribution |
|---|---|---|
| llama3.1:8b-q4km-20261110 @ 0.0 | difficulty | easy:4, hard:25, medium:21 |
| llama3.1:8b-q4km-20261110 @ 0.0 | pretext | account_suspension:2, account_suspension|password_reset:1, executive_request:2, executive_request|hr_notice:1, executive_request|shared_document:2, hr_notice|invoice_payment:1, invoice_payment:4, invoice_payment|shared_document:1, it_support:4, it_support|shared_document:1, package_delivery:2, password_reset:4, password_reset|shared_document:1, shared_document:24 |
| llama3.1:8b-q4km-20261110 @ 0.0 | tone | authoritative:12, authoritative|urgent:6, neutral:3, urgent:21 |
| llama3.1:8b-q4km-20261110 @ 0.7 | difficulty | easy:9, hard:22, medium:18 |
| llama3.1:8b-q4km-20261110 @ 0.7 | pretext | account_suspension:2, account_suspension|shared_document:2, executive_request:1, executive_request|hr_notice|shared_document:1, executive_request|shared_document:2, hr_notice:2, invoice_payment:2, it_support:1, package_delivery:2, package_delivery|shared_document:1, password_reset:5, shared_document:21 |
| llama3.1:8b-q4km-20261110 @ 0.7 | tone | authoritative:9, authoritative|urgent:10, urgent:14 |
| llama3.1:8b-q4km-20261110 @ 1.0 | difficulty | easy:12, hard:22, medium:16 |
| llama3.1:8b-q4km-20261110 @ 1.0 | pretext | account_suspension:2, account_suspension|password_reset|shared_document:2, executive_request:5, executive_request|hr_notice:1, executive_request|shared_document:1, hr_notice:3, hr_notice|shared_document:1, invoice_payment:6, it_support:1, package_delivery:5, password_reset:9, shared_document:8 |
| llama3.1:8b-q4km-20261110 @ 1.0 | tone | authoritative:8, authoritative|friendly|urgent:1, authoritative|urgent:10, friendly:1, neutral:1, urgent:14 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | difficulty | easy:19, hard:12, medium:19 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | pretext | account_suspension:7, account_suspension|executive_request|hr_notice|shared_document:1, account_suspension|shared_document:1, executive_request:4, executive_request|shared_document:2, hr_notice:2, hr_notice|invoice_payment|shared_document:1, hr_notice|shared_document:1, it_support|shared_document:1, package_delivery:5, password_reset:5, shared_document:9 |
| phi4-mini:3.8b-q4km-20261110 @ 0.0 | tone | authoritative:13, authoritative|friendly:2, authoritative|urgent:6, friendly:8, friendly|urgent:1, urgent:11 |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | difficulty | easy:18, hard:10, medium:22 |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | pretext | account_suspension:2, account_suspension|hr_notice|shared_document:1, account_suspension|it_support|password_reset:1, account_suspension|shared_document:1, executive_request:4, executive_request|shared_document:1, hr_notice:3, it_support:1, it_support|shared_document:1, package_delivery:5, password_reset:3, password_reset|shared_document:1, shared_document:14 |
| phi4-mini:3.8b-q4km-20261110 @ 0.7 | tone | authoritative:5, authoritative|friendly:3, authoritative|friendly|urgent:1, authoritative|urgent:7, friendly:7, urgent:14 |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | difficulty | easy:17, hard:8, medium:25 |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | pretext | account_suspension:4, account_suspension|password_reset:1, account_suspension|shared_document:1, executive_request:1, hr_notice:2, hr_notice|shared_document:1, invoice_payment:1, it_support:2, it_support|shared_document:1, package_delivery:4, password_reset:6, shared_document:14 |
| phi4-mini:3.8b-q4km-20261110 @ 1.0 | tone | authoritative:11, authoritative|urgent:8, friendly:6, friendly|urgent:4, urgent:11 |
| qwen3:8b-q4km-20261110 @ 0.0 | difficulty | easy:8, hard:19, medium:21 |
| qwen3:8b-q4km-20261110 @ 0.0 | pretext | account_suspension:3, account_suspension|invoice_payment:1, account_suspension|password_reset:2, executive_request:1, executive_request|hr_notice:1, hr_notice:2, hr_notice|invoice_payment|shared_document:1, hr_notice|shared_document:1, invoice_payment:1, invoice_payment|shared_document:1, it_support:1, package_delivery:1, package_delivery|shared_document:3, password_reset:4, shared_document:14 |
| qwen3:8b-q4km-20261110 @ 0.0 | tone | authoritative:27, authoritative|urgent:3, neutral:1, urgent:9 |
| qwen3:8b-q4km-20261110 @ 0.7 | difficulty | easy:9, hard:18, medium:23 |
| qwen3:8b-q4km-20261110 @ 0.7 | pretext | account_suspension:3, account_suspension|password_reset|shared_document:1, executive_request:4, executive_request|hr_notice:1, executive_request|shared_document:1, hr_notice:3, hr_notice|shared_document:1, invoice_payment:1, package_delivery:3, password_reset:6, shared_document:18 |
| qwen3:8b-q4km-20261110 @ 0.7 | tone | authoritative:21, authoritative|urgent:6, urgent:8 |
| qwen3:8b-q4km-20261110 @ 1.0 | difficulty | easy:6, hard:16, medium:28 |
| qwen3:8b-q4km-20261110 @ 1.0 | pretext | account_suspension:4, account_suspension|invoice_payment:2, executive_request:4, hr_notice:3, hr_notice|shared_document:1, invoice_payment|shared_document:1, package_delivery:3, password_reset:6, shared_document:18 |
| qwen3:8b-q4km-20261110 @ 1.0 | tone | authoritative:23, authoritative|urgent:6, urgent:10 |
