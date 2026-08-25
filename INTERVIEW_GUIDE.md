# Interview guide

Spoken-ready. Evidence is in the files named. Independent research implementation by Pavanam Thomas — not a protocol job.

## 15 seconds

I built a mechanism lab for AMMs and liquidations. The flagship is that a correct spot price is the wrong finite-trade price: 2,000 X at p=1 is not 2,000 Y. I check that against xy=k.

## 30 seconds

Target is identification, not yield. IL at r=2 is −5.7% versus a hold while the LP is still up in Y. A borrower with equity 20 is liquidatable at HF 0.96. Liquidations that sell X into the same pool push p from 0.55 to 0.53.

## 60 seconds

Research question: when does a mechanism that should stabilize a market amplify a shock. Assumptions are in MODEL_ASSUMPTIONS.md. The hardest honest result was that TWAP did not automatically crash harder on my persistent path — delayed *did* liquidate less on a brief dip because it was stale. Independent checks: closed-form y Δx/(x+Δx), HF arithmetic, k at f=0. Limitation: this Pool is not Uniswap. Change the oracle lag or the close factor and I can tell you which JSON field should move before we run it.

## 90 seconds

Add LVR ≠ IL (discrete proxy 2.80 vs IL −17%; n·σ²/8·V0 is a third number), ordering (0.62 vs 0.70), a planted mixing-weight OLS that recovers w, and the LOB analogy that is only partly valid. Redesign ranks p_end and extra dump, not tied event counts. Invite: stop selling seized X into the AMM and predict what happens to p_end versus the external arb price.

## Defense cards

**Q: Why isn’t spot the trade price?**
20s: It is dy/dx at 0. Finite sale gets y/(x+Δx).
Check: 2000/12000×10000=1666.67
Limit: fee 0.

**Q: Did the LP lose money at r=2?**
20s: Not in Y versus t=0. They lost versus hold.
Equation: 2√r/(1+r)−1
Limit: Y numeraire.

**Q: Solvent and liquidatable?**
20s: Threshold 0.8. Equity 20, HF 0.96.
Limit: one collateral.

**Q: Safer oracle?**
20s: Safer against which shock. Delayed skipped brief-dip licks by being stale.
Limit: this cascade, not Aave.

**Q: Is LVR adverse selection?**
20s: Related intuition, different benchmark. See LOB_VS_AMM.
Limit: no GM μ in the AMM.

**Q: Did you estimate the dump share?**
20s: On planted instruments, OLS recovers w. Calling the cascade twice is not that estimator.
Limit: synthetic mix only.

---

## Bank (~30)

### Advanced

1. Write y_out for a fee-free sale of Δx. (`amm.py`)
2. Why does Δx=0.01 matching to 4 d.p. not license Δx=2,000?
3. k at f=0 versus k at f>0. What is credited on input?
4. IL(r) formula. Show IL(2)=IL(1/2).
5. V_lp vs V0 vs V_hold at r=2. Which can be up while IL is negative?
6. HF vs equity at threshold 0.8 and at 1.
7. Close-factor seize with a 5% penalty. Units of X.
8. TWAP is an average of which spots? Window 5 vs 15.
9. Delayed oracle: which history index is the quote?
10. Why n_liq_events can tie across redesign levers.

### Expert

11. Discrete LVR proxy versus n·σ²/8·V0. Which is the Milionis integral? Neither.
12. Why a pre-specified (σ, f) grid cannot grow after you see a sign.
13. Cascade extra dump: p_end vs the post-arb mark. What sale causes it?
14. Ordering A vs B: why k per swap is not k over the block as an invariant of order.
15. CL in-range swap: Δx_real = Δx_virt. What happens if p' < pa?
16. Capital efficiency at [0.5, 2] vs full range, same L.
17. Planted mix: OLS of Δlog p on (ε_mech, ε_ext). What collinearity kills it?
18. Why “run cascade twice and subtract” is not a mixing-weight estimator.
19. Redesign: rank p_end, not event count. When would counts split?
20. LOB stale bid vs AMM arb. Name two breaks in the analogy.

### Adversarial expert

21. Restem if seized X is sold on a *different* pool. Which DF-C2 option becomes live?
22. Switch numeraire to X. Which IL sentence in DF-B1 must be rewritten rather than flipped?
23. Make delay a block-timestamp TWAP instead of a lag index. Which tests stop meaning what they say?
24. Add a rebate to the liquidator and keep the same p_end. Why the item is defective.
25. Fee large enough that LP beats the rebalancer on one grid cell. Do you add a cell? No.
26. v3 tick crossing. If you key “this is Uniswap,” the uniqueness audit fails.
27. Argue that deeper pool is always safer. Point to the shock clock in `compare_oracles`.
28. Treat λ from the other lab as AMM LVR. Category error; do not import mmxlab.
29. Threshold=1. HF<1 and equity<0 almost coincide. Restem DF-C1; do not dual-key.
30. If paper IL were reported as −5.72% of V0, what defect class is that?

Stop. Mechanism, failure, check, limit. Do not narrate a CV.
