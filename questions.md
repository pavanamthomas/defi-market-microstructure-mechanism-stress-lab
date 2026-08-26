# Questions I use on this lab

If I cannot point at a file, the sentence dies.

1. When do marginal and average AMM prices coincide? Limit Δx → 0, not “when p = 1”. `amm.py`
2. Can IL be negative while V_lp > V0? `reports/il.json`
3. Can arb improve efficiency and still impose LVR? `reports/lvr.json`
4. When is LVR the better benchmark than IL? Decision, not a slogan.
5. Can a manipulation-resistant oracle worsen a crash? Shock process. `reports/oracles.json`
6. Solvent and liquidatable? Threshold < 1. `reports/solvent_liquidatable.json`
7. Can liquidation create the next liquidation? Same AMM. cascade p_end < shock_to
8. When does concentrated liquidity raise inventory risk? Leave the band.
9. How do fees change arb and oracle incentives? k growth vs LVR.
10. Which MEV is stale state rather than information? Labelling in `ordering.py`, not a bot.
11. What breaks in the LOB–AMM analogy? `docs/LOB_VS_AMM_LIQUIDITY_SUPPLY.md`
12. Weakest flagship assumption? Liquidators sell X into *this* pool.
13. Rank redesign levers when n_liq_events ties. Counts vs p_end. `reports/redesign.json`
14. Does OLS recover a planted dump weight? Cascade-twice is not that estimator. `reports/mix.json`
15. Three LVR numbers: which is the Milionis integral? None of them. `reports/lvr.json`
16. Tiny-trade rounding. Average and spot can match to four decimals at Δx = 0.01. That is not a method.
17. Ordering end prices. 0.62 vs 0.70 depending on sequence.
18. Protocol-specific vs mechanism. This `Pool` vs Uniswap.

One pool, one collateral, no live liquidator competition.
