# Pre-analysis predictions

Written before `python -m defxlab cases`. Do not add a row after seeing JSON.

| Prediction | Object | Licensed if wrong |
| --- | --- | --- |
| Δx=2000 at p=1 overstates Y by 20% | `reports/finite_trade.json` | Invariant is not xy=k |
| Tiny Δx can match naive to 4 d.p. and still not license the method | same | DF-A2 |
| r=2: IL ≈ −5.72%, V_lp > V0, V_lp < V_hold | `reports/il.json` | Numeraire or hold benchmark |
| Discrete LVR proxy ≠ IL and ≠ n·σ²/8·V0 | `reports/lvr.json` | Labels mixed |
| Equity 20 and HF 0.96 at threshold 0.8 | `reports/solvent_liquidatable.json` | HF formula |
| Spot cascade p_end < 0.55 after liquidations sell X into the pool | `reports/cascade_spot.json` | Feedback not identified |
| Delayed oracle liquidates less on a brief dip | `reports/oracles.json` | Staleness not the clock |
| Ordering A vs B end spots differ | `reports/ordering.json` | Sequencer commutes |
| Redesign event counts may tie while extra_dump splits | `reports/redesign.json` | Ranked on counts |
| Planted mix recovers w≈0.4 | `reports/mix.json` | Instruments collinear |
