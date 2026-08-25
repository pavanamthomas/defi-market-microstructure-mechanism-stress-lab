# Interview guide

## 15 seconds

I built a mechanism lab for AMMs and liquidations. The flagship is that a correct spot price is the wrong finite-trade price: 2,000 X at p=1 is not 2,000 Y. I check that against xy=k.

## 30 seconds

Target is identification, not yield. IL at r=2 is −5.7% versus a hold while the LP is still up in Y. A borrower with equity 20 is liquidatable at HF 0.96. Liquidations that sell X into the same pool push p from 0.55 to 0.53.

## 60 seconds

Research question: when does a mechanism that should stabilize a market amplify a shock. Assumptions are in MODEL_ASSUMPTIONS.md. The hardest honest result was that TWAP did not automatically crash harder on my persistent path — delayed *did* liquidate less on a brief dip because it was stale. Independent checks: closed-form y Δx/(x+Δx), HF arithmetic, k at f=0. Limitation: this Pool is not Uniswap. Change the oracle lag or the close factor and I can tell you which JSON field should move before we run it.

## 90 seconds

Add LVR ≠ IL (2.80 vs −17%), ordering (0.62 vs 0.70), and the LOB analogy that is only partly valid. Invite: stop selling seized X into the AMM and predict what happens to p_end versus the external arb price.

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

## Bank (compressed)

Advanced: k at f=0; k at f>0; IL symmetry; HF vs equity; CL exit; TWAP definition; average vs spot; close factor; numeraire; fee-on-input.
Expert: LVR vs IL; cascade extra dump; ordering; CL efficiency; OEV vs arb; redesign event-count vs p_end; tiny-trade rounding; delayed vs spot; threshold=1 flip; analogy breaks.
Adversarial: restem if liq does not hit AMM; restem if dx→0; fee large vs LVR sign; third-asset numeraire; pro-rata vs FIFO in the *other* lab not imported here; v3 ticks vs virtual reserves; sequencer that batches liq at TWAP; bad-debt haircut missing; MEV as PIN; averaging IL with a loan HF.
