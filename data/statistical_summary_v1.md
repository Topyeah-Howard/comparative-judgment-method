# Statistical Summary of Verification Tests (De-identified Aggregate Layer)

Supplementary to: "The Comparative Judgment Method — Methodological Paper Report" (Hua Wei)

Purpose: This document provides the de-identified aggregate statistics behind the paper's Chapter 7 claims, so that screening editors and readers can inspect concrete numbers without access to the (confidential) raw session records. All figures below are exactly those stated in the published paper; nothing here goes beyond what the paper itself claims. The raw execution records remain private under a sha256 tamper-evidence commitment (see verification_log_three_tests_one_batch.md); inspection of originals available on request.

---

## 1. Structural-level simulations (fixed-seed code experiments, no model variable)

N = 40,000 per hypothesis, fixed random seed, reproducible via `structural_simulation_suite_v1.py` (Python 3.10+).

| Hypothesis | Verdict | Reading |
|---|---|---|
| H1: rule-based aggregation vs arithmetic aggregation | Directionally supported, preset criterion not met | 1.9x separation gain (preset 2x); prop-layer error 0% vs 27.7%; new finding: advantage is conditional on concentrated failures — reverses under dispersed failure |
| H2a: errors within commitment < alpha | Directionally supported, conservative | 1.75% < 5% |
| H2b: abstention concentrates on the near-indistinguishable layer | Supported (conditional) | 94.4% vs 7.6%; applicability condition: when hard-judging near-ties costs more than abstaining |
| H3: comparative chain vs absolute merge | Supported | Kendall tau 0.756 vs 0.596 |
| H3b: partial immunity (residual > 0) | Supported | candidate-specific deviation residual > 0, consistent with Sec. 4.6 prediction |

## 2. Trial 1: single-event clue identification — one-batch three-arm test

Task (de-identified): information identification over 200+ retrieval clues for one event, answering five load-bearing questions. All three arms generated in one execution batch (same model version glm-5.3-flash, same deployment window 2026-11-09 20:22:20–20:30:15 UTC+8; machine-verified — session ID, sha256 fingerprint, and line-level locations in the verification log).

| Arm | Configuration | Aggregate result |
|---|---|---|
| Arm 1 | bare model, narrative output | 4 errors present: unsupported strong assertion (1), interpretation stated as fact (1), reconciliation failure (1), unnoticed mutual exclusion (1) |
| Arm 2 | rule chain, narrative output (no triple-card decomposition) | detects all 4 Arm-1 errors; exhaustive-reading-type blind spots: 0 detected |
| Arm 3 | triple-card decomposition + rules | detects 4 additional errors beyond Arm 2 — all in the common blind-spot set of Arms 1 and 2: reasoning gap (1), evidence layering (1), provenance break (1), symmetric accounting (1) |

Ablation logic: Arms 2 and 3 share the same rule library; the only difference is triple-card decomposition, so the Arm3-minus-Arm2 difference (0 -> 4 detections on blind-spot types) isolates the net contribution of the decomposition method.

Registered limitation: Trial 1 currently n = 1 event.

## 3. Trial 2: corpus identification — 1,802 public texts, three arms

Task (de-identified): load-bearing-proposition retrieval and adjudication over a 1,802-text corpus (keyword scan -> adjudication). Arm 3 performs full close reading of all 65 scan hits.

| Metric | Arm 1 (scan-only) | Arm 2 (mechanical rules) | Arm 3 (rules + full close reading) |
|---|---|---|---|
| False-positive removal | 0/14 | 8/14 (~57%) | 14/14 (100%) |
| Semantic classification of true hits | none | 0 (mechanical rules produce no classification) | complete distribution (20/6/5/0) |
| Key-event detection | 0 | 0 | 2 missed-detection patterns found and added to rule library |
| Unassigned residual | 38 texts delivered as-is | 38 texts (mechanical rules cannot adjudicate) | cleared to zero |
| New findings | 0 | 0 | 3 |

De-identified detection cases: 7 cases published in the paper (Sec. 7.4) with instance text neutralized; detection-rate improvement on self-correction events 50% -> 100% after vocabulary iteration.

Honest calibration note: no external ground-truth anchor exists, so all accuracy figures are relative readings with Arm 3 full close reading as the baseline (comparative-evaluation convention; see paper Secs. 1.2, 4.4). Arm 2's rule patterns were back-fed from Arm 3's close reading — Arm 2 measures the mechanical-execution ceiling of the current rule library, not independent discovery capability.

## 4. Verification coverage (honest scope statement)

- All listed results were verified item-by-item by the author — coverage = marked items only; unmarked potential errors are unknown by construction.
- A full strict-judgment pass over all Arm-3 outputs produced zero new residual buckets and zero counter-evidence items (no anomaly = parsing correct, within traversal scope).
- Scope discipline: claims do not exceed verified coverage; simulation evidence is directional, not effect proof (paper Sec. 7.6, G-03).

## 5. Data availability

- Reproducible simulation code: `structural_simulation_suite_v1.py` (fixed seed).
- Execution-integrity evidence: `verification_log_three_tests_one_batch.md` (session ID, model field, millisecond timestamps, sha256 commitment, line locations).
- Raw session record (34.7 MB JSONL): retained privately; contains identifiable/confidential content and is not published. sha256 fingerprint at extraction: 864951d64b20783ab7f207ac5ea64760c0831bf47b47f200ed10c09366f40d2e. Inspection available on reasonable request.
