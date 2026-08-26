# Flagship: the liquidation that moves its own trigger

## 1. Question

When does a local pricing mechanism amplify rather than merely transmit an external shock?

## 2. System

CPMM (x=y=10,000, fee 0.003). Three borrowers, collateral X, debt Y, threshold 0.8. Liquidators seize X and *sell it into the same pool*. Oracle ∈ {spot, TWAP, delayed}.

## 3. Assumptions

Toy sequencer. No chain. Close factor 0.5. Penalty 5%. External arb to `shock × p0` then liquidations.

## 4–5. Equations

HF = (collateral × p × 0.8) / debt. Liquidatable iff HF<1.
Fee-on-input CPMM as in `Pool.sell_x`.

## 6. Baseline / shock

Warm-up pushes. External price ×0.55.

## 7–10. Oracle and second round

Spot oracle: 3 liquidations, p_end=0.527 < 0.55.
Delayed, brief dip: 1 liquidation, p_end=0.546.
The extra dump is X sold into xy=k, not a second external shock.

## 11. Alternative oracle

`compare_oracles()`. Delayed is not uniformly safer. It skipped liquidations by being stale.

## 12. Independent checks

k accounting per swap. HF arithmetic 120×0.8/100=0.96. Tests in `test_cascade.py`.

## 13. Sensitivity

Deeper pool, smaller close factor, TWAP window: `redesign_table()`. Rank **p_end** and **extra_dump** (p_after_shock − p_end). On the current shock, `n_liq_events` can sit still while p still moves. Do not retune the shock to un-tie counts.

## 14. Limits

One pool, one collateral, no bad-debt socialisation, no live liquidator competition.

## 15. Assessment

DF-C2.

## 16. Recruiter

What would falsify feedback? Stop selling seized X into this AMM.

## Before you run

Predict whether p_end is below the external arb price after the first liquidation. Then `python -m defxlab cases`.

## Mini-paper map

The protocol asked for twenty-one slots. They live in named files, not as empty headings here.

| Slot | Where |
| --- | --- |
| Research question / motivation | opening sections above |
| Formal model / assumptions | `src/defxlab/amm.py`, `lending.py`, `cascade.py`; [MODEL_ASSUMPTIONS.md](MODEL_ASSUMPTIONS.md) |
| Data | STRUCTURAL_SYNTHETIC, [DATA_POLICY.md](DATA_POLICY.md) |
| Identification limits | [ISSUES.md](ISSUES.md) |
| Main results | p_end after dump; brief-dip oracle ranking |
| Competing mechanism | [docs/SAME_OBSERVABLE_DIFFERENT_MECHANISM.md](docs/SAME_OBSERVABLE_DIFFERENT_MECHANISM.md) |
| Falsification | seize-and-hold; [docs/WHAT_WOULD_FALSIFY_THIS.md](docs/WHAT_WOULD_FALSIFY_THIS.md) |
| Counterfactual | `redesign_table()` |
| Assessment / verification | DF-C4, DF-E3, DF-E4; `rejected_assessment_items/` |
| Recruiter | [RECRUITER_GAUNTLET.md](RECRUITER_GAUNTLET.md) |
