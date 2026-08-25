# Failures and corrections

## 2026-08-25 — tiny-Δx average vs spot

**Component:** `test_limit_dx_zero_average_to_spot` with Δx=1e-8

**Symptom:** average printed *above* spot (FP), then with Δx=1e-4 the gap was ~2.5e-8 not 1e-8.

**Why:** dy/dx = y/(x+dx) theoretically. Float cancellation on 1e-8.

**Correction:** Δx=1e-4, tolerance 1e-7, and keep avg < spot.

**Regression:** that test.

## 2026-08-25 — redesign n_liq_events tied

**Component:** `redesign_table`

**Symptom:** every variant reported 5 liquidation *events* on this shock.

**Why:** two borrowers × several rounds with small close factor still count events. Event count is the wrong ranking.

**Correction:** Rank p_end and extra_dump in `redesign_table()`. Do not retune the shock to make a prettier count table.

**Remaining:** the table is a lever list, not an optimum. Event counts may still tie.

## 2026-08-25 — LVR is not the Milionis integral

**Component:** `path_lvr_vs_il`

**Symptom:** One seed-7 fee-free path, one number called LVR.

**Correction:** Discrete proxy labelled as such; add n·σ²/8·V0; freeze `(σ, f)` in `PRE_SPECIFIED_LVR_GRID`.

**Remaining:** path integral along V_t is still open (`ISSUES.md`).

