# Recruiter gauntlet

Fifteen questions. Evidence is in the named files.

| # | Challenge | Why hard | Evidence |
| --- | --- | --- | --- |
| 1 | When do marginal and average AMM prices coincide? | Limit Δx→0, not “when p=1”. | `amm.py`, DF-A1 |
| 2 | Can IL be negative while V_lp>V0? | Benchmark. | `reports/il.json` |
| 3 | Can arb improve efficiency and still impose LVR? | Two gaps. | `reports/lvr.json` |
| 4 | When is LVR the better benchmark than IL? | Decision, not a slogan. | DF-B2 |
| 5 | Can a manipulation-resistant oracle worsen a crash? | Shock process. | `reports/oracles.json`, DF-C2 |
| 6 | Solvent and liquidatable? | Threshold < 1. | `reports/solvent_liquidatable.json` |
| 7 | Can liquidation create the next liquidation? | Same AMM. | cascade p_end < shock_to |
| 8 | When does CL raise inventory risk? | Leave the band. | `concentrated.py` |
| 9 | How do fees change arb and oracle incentives? | k growth vs LVR. | `Pool.fee` |
| 10 | Which MEV is stale state rather than information? | OEV labelling. | `ordering.py` |
| 11 | What breaks in the LOB–AMM analogy? | LVR ≠ μ. | `docs/LOB_VS_AMM_LIQUIDITY_SUPPLY.md` |
| 12 | Weakest flagship assumption? | Liquidators sell X into *this* pool. | WHAT_WOULD_FALSIFY |
| 13 | Rank redesign levers when n_liq_events ties. | Counts vs p_end. | `reports/redesign.json` |
| 14 | Does OLS recover a planted dump weight? | Cascade-twice is not that estimator. | `reports/mix.json` |
| 15 | Three LVR numbers: which is the Milionis integral? | None. | `reports/lvr.json` |
